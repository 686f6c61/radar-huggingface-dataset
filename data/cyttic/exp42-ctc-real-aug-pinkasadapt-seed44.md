# cyttic/exp42-ctc-real-aug-pinkasadapt-seed44

## Resumen

`exp42-ctc-real-aug-pinkasadapt-seed44` es un modelo de reconocimiento de texto manuscrito historico (HTR) desarrollado por el usuario de Hugging Face `cyttic` dentro del experimento "Pinkas pilot" (exp42). El modelo emplea una arquitectura Vision Transformer (ViT) con cabecera CTC para la lectura de lineas de texto manuscrito, y ha sido entrenado desde cero (finetune from scratch) con la semilla 44 sobre 564 lineas reales del conjunto de datos Pinkas, que agrupa documentos manuscritos historicos de libros de actas comunitarios judios.

El entrenamiento incorpora aumentacion de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py` y utiliza 18 paginas de adaptacion del corpus Pinkas. Sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estiramiento de contraste y decodificacion voraz/greedy), el modelo alcanza un CER de 0,1954 y un WER de 0,5817.

Es relevante para la comunidad de investigacion en HTR porque documenta una configuracion reproducible (semilla fija, datos de entrenamiento y evaluacion declarados, predicciones de desarrollo publicadas) en un ambito donde los modelos suelen ser propietarios o carecen de trazabilidad. El modelo cuenta con 87.279.756 parametros y un repositorio de 0,3 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura ViT para lectura de lineas manuscritas (CTC reader), es decir, un codificador visual tipo Vision Transformer acoplado a una salida CTC que permite alinear secuencias de caracteres sin segmentacion previa. Se ha entrenado "from scratch" (sin inicializacion a partir de un modelo preentrenado, segun la model card) con la semilla 44 sobre 564 lineas reales procedentes de 18 paginas de adaptacion del corpus Pinkas.

El entrenamiento aplica aumentacion de datos en tiempo de ejecucion mediante el script `exp42_pinkas/pinkas_augment.py`. No se documenta en la informacion disponible el numero de tokens, la composicion detallada del dataset, ni el uso de tecnicas de alineamiento como RLHF o DPO (no aplicables en un modelo de reconocimiento de caracteres). La evaluacion se realiza con decodificacion voraz (greedy) sobre 3 paginas de desarrollo (108 lineas) con estiramiento de contraste, obteniendo CER 0,1954 y WER 0,5817.

Los datos provienen de *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito historico (HTR) sobre lineas de imagenes escaneadas.
- Transcripcion a nivel de caracter con alineamiento CTC, sin necesidad de segmentacion manual.
- Robustez frente a variaciones de contraste gracias al preprocesamiento con estiramiento de contraste documentado en la evaluacion.
- Aumentacion de datos integrada en el pipeline de entrenamiento para mejorar generalizacion sobre dominios historicos.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes, multilingue ni modo de pensamiento.
- No se documenta soporte de function calling ni de conversacion multi-turno.

## Casos de uso

- Digitalizacion de libros de actas comunitarios (pinkasim): el modelo transcribe lineas manuscritas historicas y permite construir indices buscables sobre fondos archivisticos, aprovechando su entrenamiento especifico sobre el corpus Pinkas.
- Investigacion en HTR academica: sirve como linea base reproducible (semilla 44, configuracion declarada, predicciones de desarrollo publicadas) para comparar nuevas tecnicas de aumentacion o arquitecturas ViT-CTC.
- Procesamiento por lotes de colecciones archivisticas: al ser un modelo CTC ligero (87,3 M de parametros), puede ejecutarse sobre lotes de imagenes de linea para generar transcripciones preliminares con revision humana posterior.
- Generacion de transcripciones iniciales para etiquetado asistido (active learning): las predicciones del modelo pueden usarse como punto de partida para que transcriptores corrijan y amplien datasets de entrenamiento.
- Integracion en pipelines de preservacion digital: combinado con segmentacion de lineas externa, el modelo puede incorporarse en flujos de digitalizacion de manuscritos con control de calidad basado en CER/WER.
- Evaluacion comparativa de aumentaciones: el script de aumentacion y las metricas de desarrollo permiten reproducir experimentos y aislar el efecto de la aumentacion en documentos historicos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,1954 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,5817 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla del CER y WER de desarrollo indicados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32, ~87,3 M de parametros): en torno a 0,35-0,5 GB solo para pesos, mas memoria de activaciones para imagenes de linea (depende de la resolucion de entrada, no especificada).
- Cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion a escala: T4, L4, A10, A100 o H100, aunque el modelo es lo suficientemente pequeno para no requerir aceleradores de gama alta.
- Opciones de despliegue: al estar en formato safetensors con arquitectura ViT+CTC, puede servirse con frameworks estandar de PyTorch/TorchServe o scripts propios; no se documenta compatibilidad con vLLM, Ollama, llama.cpp ni TGI (no disponibles para este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-real-aug-pinkasadapt-seed44 | 87.279.756 | no disponible | CER 0,1954 / WER 0,5817 en dev Pinkas | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas ViT-CTC para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada sobre modelos directamente comparables de la misma categoria (HTR ViT-CTC sobre Pinkas) con metricas equiparables.

## Limitaciones y advertencias

- La licencia `cc-by-nc-sa-4.0` prohibe el uso comercial y obliga a compartir derivados bajo la misma licencia (share-alike), lo que limita su adopcion en productos propietarios.
- Entrenado sobre solo 564 lineas reales de 18 paginas del corpus Pinkas; la generalizacion a otros manuscritos, estilos caligraficos o idiomas no esta documentada y es previsiblemente limitada.
- El WER de 0,5817 indica una tasa de errores por palabra alta, por lo que las transcripciones requieren revision humana en la mayoria de los casos.
- El CER de 0,1954 se mide tras estiramiento de contraste y decodificacion greedy; sin ese preprocesamiento el rendimiento puede degradarse.
- No se documentan los idiomas soportados ni el alfabeto de salida; el corpus Pinkas contiene texto historico en hebreo y otros idiomas, pero la model card no lo confirma como capacidad general.
- Riesgo de alucinacion (insercion o sustitucion de caracteres) inherente a la decodificacion CTC sin modelo de lenguaje externo.
- No se documentan sesgos especificos, pero el entrenamiento sobre un unico corpus historico puede introducir sesgos hacia su tipologia documental.
- Al tratarse de un modelo sin pipeline declarado en el Hub, el uso requiere cargar los pesos manualmente y conocer la arquitectura ViT+CTC del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-pinkasadapt-seed44
- Dataset citado: *The Pinkas Dataset*, Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0) — referencia mencionada en la model card; no se proporciona URL directa.
