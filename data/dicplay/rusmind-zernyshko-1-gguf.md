# DICPlay/RusMind-Zernyshko-1-GGUF

## Resumen

RusMind Zernyshko 1 es un modelo de lenguaje de 35,46 millones de parametros desarrollado por DICPlay, entrenado desde cero (from scratch) y especializado en ruso. Se trata del miembro mas pequeno de la familia RusMind, una linea de modelos de autoria rusa que abarca desde este modelo hasta variantes de mayor tamano como Malysh, Momentum, Vspyshka, Sokol y Znanie. El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp, LM Studio y Ollama, con un peso de aproximadamente 70 MB en F16.

Su propuesta de valor es la ejecucion totalmente offline en hardware extremadamente limitado: el autor afirma haberlo ejecutado en un telefono Nokia N95, un frigorifico inteligente y una tetera. Con una ventana de contexto de 1024 tokens y formato de dialogo ChatML, esta pensado para experimentacion, demostraciones de inferencia local y tareas conversacionales muy basicas en ruso, no para produccion general.

La relevancia actual del modelo es mas conceptual que practica: demuestra que es posible entrenar y desplegar un modelo conversacional desde cero en un espacio de 70 MB. No obstante, su tamano, su limitado contexto y su licencia restrictiva para uso comercial lo sitúan en el terreno de la curiosidad tecnica y la investigacion, no en el de aplicaciones reales de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas, dimension 512), entrenado desde cero |
| Parametros totales | 35.463.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 (unico archivo publicado: 72 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay), licencia propia con restricciones comerciales |
| Formato de pesos | GGUF (F16); safetensors disponible en el repositorio DICPlay/RusMind-Zernyshko-1 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension de 512 y 35,46 millones de parametros totales, entrenado completamente desde cero sin partir de un modelo base existente. El formato de dialogo es ChatML y la ventana de contexto esta limitada a 1024 tokens. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El autor no detalla innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, mezcla de expertos u otras). La unica caracteristica destacable documentada es su reducido tamano, que permite inferencia en CPU y en dispositivos de muy bajos recursos mediante llama.cpp.

## Capacidades

- Generacion de texto conversacional en ruso, con formato de dialogo ChatML.
- Razonamiento y conocimiento general muy limitados, coherentes con un modelo de 35 millones de parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue practicamente nula: solo ruso declarado.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- Ejecucion offline en hardware de muy bajos recursos (CPU, dispositivos embebidos).

## Casos de uso

- Demostraciones educativas de entrenamiento desde cero: util para explicar el ciclo completo de entrenamiento de un modelo de lenguaje en charlas y cursos, dado su tamano manejable y su origen from scratch.
- Inferencia local en hardware embebido: el modelo cabe en 70 MB y puede ejecutarse en CPU, lo que permite probar pipelines de generacion de texto en dispositivos con memoria muy limitada.
- Pruebas de integracion con llama.cpp, LM Studio y Ollama: sirve como modelo de humo para validar la configuracion de estas herramientas antes de desplegar modelos mayores.
- Experimentos academicos sobre modelos de muy baja escala: permite estudiar el comportamiento de un transformer pequeno en tareas de generacion en ruso y comparar con variantes de la misma familia.
- Chat conversacional basico en ruso para entornos sin conectividad: con contexto de 1024 tokens puede mantener intercambios cortos totalmente offline.
- Evaluacion de licencias y distribucion de modelos: util para estudiar las implicaciones practicas de una licencia propia restrictiva en la publicacion de pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70-100 MB en F16; inferior a 100 MB en cualquier cuantizacion adicional.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, incluida la mayoria de iGPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-1-GGUF -cnv`), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-1-GGUF`), LM Studio (buscando "RusMind Zernyshko") y Transformers con los pesos safetensors del repositorio DICPlay/RusMind-Zernyshko-1.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind Zernyshko 1 | 35,46 M | 1024 | Ruso | RusMind License (restrictiva) | GGUF, safetensors |
| RusMind Zernyshko 1.6 | No disponible | No disponible | Ruso | RusMind License | GGUF |
| RusMind Malysh 4.7 | No disponible | No disponible | Ruso | RusMind License | No disponible |
| Modelos comparables de otro autor | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de las variantes de la misma familia para establecer una comparacion cuantitativa rigurosa con alternativas externas.

## Limitaciones y advertencias

- Capacidad muy limitada: con 35 millones de parametros, la calidad de generacion, el razonamiento y el conocimiento factual son propios de un modelo de juguete.
- Riesgo elevado de alucinacion y de respuestas incoherentes, especialmente fuera de conversaciones cortas.
- Contexto maximo de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ruso; no se declara capacidad en castellano ni en otros idiomas.
- Licencia RusMind License: uso gratuito solo para fines personales, no comerciales, de investigacion y evaluacion. El uso comercial, la reventa, la distribucion de versiones modificadas y la integracion en productos requieren contrato escrito con DICPlay.
- El modelo se distribuye "tal cual", sin garantias.
- No se documentan sesgos especificos ni datos de entrenamiento, lo que impide evaluar su comportamiento en dominios sensibles.
- No apto para produccion en aplicaciones reales de atencion al cliente, generacion de codigo o agentes.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-1-GGUF
- Repositorio safetensors: https://huggingface.co/DICPlay/RusMind-Zernyshko-1
- Variante Zernyshko 1.6: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6
- Variante Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Variante Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Variante Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Variante Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Variante Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Variante Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
