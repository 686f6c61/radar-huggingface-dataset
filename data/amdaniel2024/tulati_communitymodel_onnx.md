# amDANIEL2024/tulati_communitymodel_onnx

## Resumen

Tulati es un sistema de traduccion automatica neuronal publicado en Hugging Face por el usuario amDANIEL2024, empaquetado en formato ONNX y disenado para traducir entre seis idiomas: ingles, acholi, ateso, luganda, lugbara y runyankole. El modelo cubre 30 direcciones de traduccion mediante diez modelos directos entrenados por pares de idiomas, colocados detras de una unica funcion `translate(text, source, target)` que enruta las peticiones.

La relevancia del proyecto reside en su enfoque para lenguas de bajos recursos de Uganda y la region: en lugar de un modelo multilingue masivo, emplea modelos pequenos por par (aproximadamente 111 MB cada uno en cuantizacion int8) y encadena modelos a traves de un idioma intermedio cuando no existe un modelo directo para el par solicitado. La calidad media en el conjunto de test SALT es de 44,9 chrF++ para pares directos y 41,6 para pares encadenados, frente a aproximadamente 12 chrF++ de una linea base que devuelve el texto fuente sin traducir.

El sistema esta pensado para ejecutarse en CPU con `onnxruntime`, sin dependencias de PyTorch, y se distribuye bajo licencia MIT. La arquitectura interna concreta de cada modelo (transformer, numero de capas, dimensiones) no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y dimensiones no disponibles); empaquetado en ONNX |
| Parametros totales | No disponible (el modelo card solo indica tamanos de descarga: 111 MB por modelo en int8, 358 MB en fp32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; los modelos son de nivel de oracion y el script divide parrafos en oraciones |
| Tipos de cuantizacion | int8 (pesos del transformer en enteros de 8 bits, embeddings y proyeccion de salida en mayor precision) y fp32 |
| Idiomas soportados | Ingles (eng), acholi (ach), ateso (teo), luganda (lug), lugbara (lgg), runyankole (nyn) |
| Licencia | MIT |
| Formato de pesos | ONNX (con tokenizador SentencePiece) |

## Arquitectura y entrenamiento

Tulati no es un unico modelo monolingue, sino un conjunto de diez modelos de traduccion directa, cada uno entrenado para un par de idiomas concreto. Un enrutador selecciona el modelo directo cuando existe para el par solicitado; en caso contrario, encadena dos modelos a traves de un idioma intermedio, eligiendo la ruta que obtuvo mejor puntuacion en el conjunto de desarrollo SALT (300 oraciones por ruta). Las rutas encadenadas por defecto y sus alternativas se documentan en el modelo card, con puntuaciones chrF++ de desarrollo que oscilan entre 36,3 y 50,2.

Los modelos se exportan a ONNX y se ejecutan con `onnxruntime`, con tokenizacion mediante SentencePiece. La cuantizacion int8 almacena los pesos del transformer en enteros de 8 bits mientras mantiene embeddings y proyeccion de salida en mayor precision; segun el autor, la diferencia media de calidad entre int8 y fp32 es de +0,01 chrF++ en las 30 direcciones. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si el entrenamiento partio de un modelo preentrenado o de inicializacion aleatoria.

## Capacidades

- Traduccion automatica entre 30 direcciones de los seis idiomas soportados (20 directas y 10 encadenadas).
- Enrutamiento automatico de pares sin modelo directo mediante idioma intermedio, con opcion de forzar una ruta concreta (`via`).
- Division automatica de parrafos en oraciones para procesar textos largos.
- Decodificacion con busqueda por haz configurable (`beam=4` por defecto).
- Ejecucion en CPU sin PyTorch, solo con `onnxruntime`, `sentencepiece`, `numpy` y `huggingface_hub`.
- Descarga selectiva de modelos por peticion (solo se descargan los modelos de la ruta solicitada).
- Interfaz de linea de comandos y API de Python (`Translator`, `translate`, `route`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentos comunitarios y administrativos en Uganda: el modelo permite traducir entre luganda, runyankole, acholi, ateso y lugbara sin infraestructura GPU, ejecutandose en CPU con unos 111 MB por modelo en int8, lo que facilita su despliegue en servidores modestos u organizaciones locales.
- Atencion ciudadana multilingue: integrado en un chatbot o formulario web, el enrutador encadena modelos cuando no hay par directo (por ejemplo, luganda a acholi via ingles) con una latencia estimada de 0,4 s por oracion en 4 nucleos de CPU.
- Localizacion de contenidos educativos y sanitarios: la division automatica de parrafos en oraciones y la opcion de busqueda por haz permiten traducir textos largos por lotes, manteniendo la calidad de pares directos como ingles a luganda (57,1 chrF++ en test SALT).
- Traduccion offline en entornos con conectividad limitada: la descarga completa en int8 ocupa 1,11 GB y el script `tulati.py --download-all` permite preparar el sistema para uso sin red, relevante en despliegues rurales.
- Investigacion en lenguas de bajos recursos: el diseno de modelos por par con enrutamiento y evaluacion en SALT ofrece una linea base reproducible y ligera para comparar tecnicas de traduccion de bajos recursos.
- Integracion en pipelines de datos: la API de Python con `return_steps=True` devuelve el texto intermedio tras cada modelo, util para auditar la calidad de rutas encadenadas en procesos de anotacion o revision humana.
- Prototipado rapido en portatiles: al no requerir PyTorch ni GPU, un desarrollador puede instalar el sistema con cuatro paquetes y traducir oraciones en segundos en un portatil convencional.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Calidad media en SALT test (chrF++, pares directos) | 44,9 |
| Calidad media en SALT test (chrF++, pares encadenados) | 41,6 |
| Linea base sin traducir (texto fuente devuelto) | ~12 chrF++ |
| Mejor direccion | Ingles a luganda: 57,1 chrF++ |
| Peor direccion | Ateso a acholi: 34,2 chrF++ |
| Diferencia int8 frente a fp32 | +0,01 chrF++ de media; maximas de -0,27 y +0,33 |
| Velocidad en CPU (4 nucleos) | ~0,2 s por oracion en par directo; ~0,4 s en par encadenado |
| Velocidad int8 frente a fp32 en CPU | 0,22 s frente a 0,23 s por oracion |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo es exclusivamente de traduccion. La evaluacion se limita al conjunto SALT (test y dev) con la metrica chrF++.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para CPU y no se han medido requisitos de GPU.
- GPU recomendadas: no disponible; el autor indica explicitamente que la GPU no se ha evaluado y que `size="auto"` selecciona fp32 cuando `onnxruntime-gpu` esta instalado, pero sin garantia de que sea mas rapido que CPU para estos modelos pequenos.
- Cabe en GPU de consumo: si, por tamano (111 MB por modelo en int8, 358 MB en fp32), pero el rendimiento en GPU no esta medido.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), script `tulati.py` de linea de comandos, API de Python `Translator`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: ~0,2 s por oracion en pares directos y ~0,4 s en pares encadenados sobre 4 nucleos de CPU; no se proporciona throughput agregado ni latencia en GPU.
- Memoria en ejecucion: no disponible; la opcion `max_loaded=2` permite limitar el numero de modelos cargados simultaneamente en memoria.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de traduccion de lenguas ugandesas en la informacion proporcionada. Como referencia estructural, se puede comparar con sistemas multilingues genericos (por ejemplo, modelos de traduccion neuronal tipo NLLB de Meta), pero no se han proporcionado resultados de benchmarks de esos sistemas en SALT ni datos de parametros de Tulati que permitan una comparacion cuantitativa rigurosa.

| Aspecto | Tulati | Alternativas multilingues genericas |
|---|---|---|
| Cobertura de idiomas ugandeses | 6 idiomas, 30 direcciones | No disponible en la informacion proporcionada |
| Tamano por modelo | 111 MB (int8) / 358 MB (fp32) | No disponible |
| Licencia | MIT | No disponible |
| Ejecucion en CPU sin PyTorch | Si, via ONNX | No disponible |
| Calidad en SALT test | 44,9 chrF++ (directos) | No disponible |

## Limitaciones y advertencias

- Los modelos son de nivel de oracion: el script divide parrafos en oraciones, por lo que la coherencia discursiva entre oraciones puede perderse.
- Diez de las 30 direcciones son encadenadas a traves de un idioma intermedio, con calidad media inferior (41,6 frente a 44,9 chrF++ en SALT test) y mayor latencia (~0,4 s frente a ~0,2 s por oracion).
- La peor direccion documentada es ateso a acholi con 34,2 chrF++, lo que indica calidad limitada en algunos pares de bajos recursos.
- La salida en int8 puede variar ligeramente segun que oraciones compartan lote; fp32 no presenta esta variabilidad.
- El rendimiento en GPU no esta medido; no debe asumirse que la ejecucion en GPU sea mas rapida que en CPU.
- No se documentan sesgos conocidos, pero al tratarse de modelos entrenados con datos de bajos recursos, es esperable una cobertura limitada de dominios especializados (legal, medico, tecnico).
- No se proporciona informacion sobre el dataset de entrenamiento, su composicion ni posibles sesgos de representacion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion ni sobre el mantenimiento del repositorio (0 descargas y 0 likes en el momento de la consulta).
- El modelo card no detalla la arquitectura interna ni la longitud de contexto, lo que dificulta evaluar su comportamiento con entradas fuera de la distribucion de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amDANIEL2024/tulati_communitymodel_onnx
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
