# logand166/LFM3-1.7B-EN-AR-Q4_K_M-GGUF

## Resumen

LFM3-1.7B-EN-AR-Q4_K_M-GGUF es una cuantizacion GGUF en 4 bits (Q4_K_M) de un ajuste fino del modelo LiquidAI/LFM3-1.7B, especializado en traduccion bidireccional ingles-arabe. Lo publica el usuario logand166 y esta pensado para ejecutarse con llama.cpp en hardware modesto, incluido CPU, con un unico archivo de 1040,82 MiB (5,0503 BPW).

El ajuste se realizo mediante SFT seguido de DPO con LoRA (r=8 sobre q_proj, k_proj, v_proj y o_proj, 63 pasos y 1.000 pares de preferencia) sobre el corpus Helsinki-NLP/opus-100 (ar-en), con pesos LoRA fusionados en el modelo base antes de exportar a GGUF F16 y cuantizar a Q4_K_M. El modelo base tiene 1.728.801.600 parametros y arquitectura Lfm3ForCausalLM.

Su relevancia es practica: ofrece traduccion EN-AR en un tamano de 1,1 GB ejecutable en portatiles y equipos sin GPU dedicada, con integracion directa en llama.cpp, llama-server (API compatible con OpenAI) y Ollama. No obstante, el autor no aporta metricas automaticas de calidad (BLEU, chrF, COMET) y advierte de una calidad asimetrica claramente superior en EN → AR que en AR → EN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,0503 BPW); el repo de pesos completos ofrece F16 |
| Idiomas soportados | Ingles y arabe (traduccion bidireccional) |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (un archivo: LFM3-1.7B-EN-AR-Q4_K_M.gguf, 1040,82 MiB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, con clase Lfm3ForCausalLM, y se adapta mediante un pipeline en dos fases: primero SFT sobre el corpus de traduccion Helsinki-NLP/opus-100 (ar-en), con frases y parrafos, y despues DPO con LoRA de rango 8 aplicado a las proyecciones q_proj, k_proj, v_proj y o_proj en fp16, durante 63 pasos y con 1.000 pares de preferencia. Los adaptadores LoRA se fusionan en el modelo base y el resultado se exporta a GGUF F16 (3298,17 MiB) y se cuantiza a Q4_K_M con llama-quantize de llama.cpp, reduciendo el tamano aproximadamente un 68 %.

Todo el entrenamiento se realizo en una unica GPU T4 de Google Colab. La perdida de entrenamiento DPO paso de 0,6817 a 0,6266 en los 63 pasos, dato que el autor senala explicitamente como senal de entrenamiento y no como medida de calidad de traduccion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Traduccion bidireccional ingles-arabe, con calidad notablemente superior en la direccion EN → AR.
- Generacion de texto conversacional en el marco del modelo base (tag "conversational").
- Instrucciones de traduccion explicitas: el modelo responde mejor cuando se indica la direccion ("Translate to Arabic:" / "Translate to English:") y se coloca el texto fuente en una linea aparte.
- Procesamiento de frases y parrafos, aunque el autor recomienda entrada a nivel de frase para mayor fidelidad.
- Ejecucion local en llama.cpp, llama-server (API compatible con OpenAI) y Ollama.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El modelo puede emitir etiquetas think en la salida, que deben eliminarse con post-procesado (por ejemplo, una expresion regular que elimine las etiquetas think).

## Casos de uso

- Traduccion EN → AR de contenido web o documentacion: el modelo traduce frases y parrafos cortos con una instruccion explicita de direccion; su tamano de 1,1 GB permite desplegarlo en servidores modestos o incluso en portatiles.
- Traduccion AR → EN de mensajes de usuario en aplicaciones de mensajeria: util para preprocesar texto arabe antes de pasarlo a otro sistema, siempre que se revise la salida porque esta direccion es la mas debil.
- Localizacion de interfaces y cadenas cortas: al funcionar a nivel de frase y con un archivo GGUF unico, se puede integrar en scripts de build o pipelines de localizacion que llamen a llama-cli o a llama-server.
- Servicio de traduccion autoalojado con API compatible con OpenAI: llama-server expone un endpoint HTTP en localhost:8080 que permite sustituir llamadas a APIs en la nube en entornos con requisitos de privacidad.
- Prototipado rapido en investigacion de NLP arabe: el modelo sirve como linea base ligera para experimentos de traduccion o para generar datos sinteticos EN-AR antes de entrenar modelos mayores.
- Asistencia a la traduccion en herramientas de escritorio: con Ollama (ollama run hf.co/logand166/LFM3-1.7B-EN-AR-Q4_K_M-GGUF:Q4_K_M) se puede integrar en editores o clientes de chat para traduccion puntual de fragmentos.
- Filtrado o normalizacion de corpus bilingues: traduccion rapida de frases para tareas de alineacion o comprobacion de calidad en pipelines de datos, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se calcularon metricas automaticas de corpus (BLEU, chrF, COMET) y que la evaluacion se limito a la perdida de entrenamiento DPO (0,6817 → 0,6266 en 63 pasos, senal de entrenamiento y no puntuacion de calidad), a las metricas de tamano tras la cuantizacion (3298,17 MiB → 1040,82 MiB) y a comprobaciones cualitativas directas en ambas direcciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos en Q4_K_M, mas la memoria del contexto y del runtime de llama.cpp; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin GPU dedicada, que es el escenario principal para el que se cuantizo.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI) y Ollama; el repo de pesos completos (LFM3-1.7B-EN-AR-DPO) permite usar Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo indica que el entrenamiento se hizo en una T4 de Google Colab.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-EN-AR-Q4_K_M-GGUF (este) | 1,73 mil millones | no disponible | Traduccion EN ↔ AR, GGUF Q4_K_M | lfm1.0 | Hugging Face, llama.cpp, Ollama |
| LiquidAI/LFM3-1.7B (base) | 1,73 mil millones | no disponible | Modelo generalista | lfm1.0 | Hugging Face |
| logand166/LFM3-1.7B-EN-AR-DPO (pesos completos) | 1,73 mil millones | no disponible | Traduccion EN ↔ AR, F16 Transformers | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de traduccion con alternativas de la misma categoria; el autor no publico metricas BLEU, chrF ni COMET. Como referencia del ecosistema, existen modelos de traduccion dedicados (por ejemplo, la familia Helsinki-NLP/opus-mt) y modelos multilingues generalistas, pero no hay datos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Calidad asimetrica: la direccion EN → AR es claramente mas fuerte que AR → EN; algunas peticiones AR → EN devuelven el texto sin traducir o parcialmente traducido.
- Sensibilidad al prompt: la redaccion de la instruccion cambia el resultado, incluida la direccion de traduccion.
- Fuga de etiquetas think en la salida: es necesario aplicar post-procesado para eliminarlas antes de mostrar el resultado.
- Parrafos largos o densos: no se garantiza una traduccion fiel; el autor recomienda entrada a nivel de frase.
- Sin control de terminologia: los terminos de dominio (legal, medico, tecnico) pueden ser inconsistentes.
- Hereda los limites de conocimiento y sesgos de un modelo base de 1,7 mil millones de parametros; no es adecuado para traduccion legal o medica de alto riesgo sin revision humana.
- Licencia: es un derivado de LiquidAI/LFM3-1.7B y su uso esta sujeto a la licencia lfm1.0 del modelo base; los datos de entrenamiento estan sujetos a los terminos de Helsinki-NLP/opus-100. Conviene revisar ambas condiciones antes de un uso comercial.
- Sin metricas automaticas de calidad publicadas: el autor recomienda evaluar con datos propios antes de usar en produccion.
- El numero de descargas (425) y likes (1) indica una adopcion limitada, por lo que hay poca validacion comunitaria disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/logand166/LFM3-1.7B-EN-AR-Q4_K_M-GGUF
- Pesos completos ajustados (Transformers): https://huggingface.co/logand166/LFM3-1.7B-EN-AR-DPO
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Runtime y cuantizacion (llama.cpp): https://github.com/ggml-org/llama.cpp/releases
