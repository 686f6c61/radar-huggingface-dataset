# kazumah/halo-eeg-alpha

## Resumen

Halo-eeg-alpha es un adaptador LoRA de rango 64 entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario kazumah. Su proposito es especializar al modelo en la seleccion de planes de analisis de potencia alfa en senales EEG y en la invocacion de herramientas externas que implementan el procesamiento de senal. El adaptador no procesa directamente arrays de EEG: recibe metadatos de la grabacion y respuestas de herramientas, y debe decidir que analisis ejecutar y reportar el cambio en dB con signo o abstenerse con una razon justificada.

El modelo se enmarca en la competicion White Circle Halo (ft-hf) y se distribuye como adaptador PEFT en formato safetensors, sin incluir los pesos del modelo base. La relevancia actual es acotada: se trata de un experimento de investigacion sobre uso de herramientas y planificacion en un dominio cientifico concreto, con resultados medidos sobre grabaciones sinteticas y un conjunto externo de EEG en reposo. No tiene validacion clinica ni pipeline definido en Hugging Face.

El adaptador esta fijado al protocolo de herramienta espectral v4 y su alcance se limita a elegir el plan y llamar a la herramienta; no interpreta formas de onda. El autor advierte explicitamente de que un plan erroneo puede devolver un numero plausible, por lo que la validacion de direccion, canales, politica de flags y minimos es obligatoria antes de aceptar cualquier resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el repositorio no incluye los pesos del base |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, fijado al commit cdbee75f17c01a7cc42f958dc650907174af0554 del modelo base. El entrenamiento se realizo con un unico run SFT estandar de Halo, semilla 42 y 64 actualizaciones de gradiente, sobre el dataset kazumah/halo-eeg-alpha. El autor senala que el dataset y el presupuesto de actualizaciones cambiaron conjuntamente, por lo que los resultados no permiten atribuir las mejoras a una sola modificacion.

Se realizaron dos runs adicionales con semillas 43 y 44 que alcanzaron 62/72 y 72/72 pares sobre las grabaciones sinteticas originales. En un desafio congelado con 24 grabaciones sinteticas nuevas y 48 peticiones reformuladas, la semilla 42 completo 65/72 pares, el base con recuperacion JSON 55/72 y el adaptador anterior 63/72. Ambos adaptadores eligieron correctamente ambos planes en 66/72 ensayos pareados, lo que constituye evidencia de transferencia mas alla del fraseo original, aunque con poca separacion entre adaptadores. El repositorio incluye un fichero checkpoint.json como recibo para identificar los pesos.

## Capacidades

- Seleccion de plan de analisis de potencia alfa a partir de una peticion en lenguaje natural y metadatos de la grabacion.
- Inicio de llamadas a un entorno de herramientas que implementa el procesamiento de senal (protocolo espectral v4).
- Reporte del cambio en dB con signo o de una razon soportada para abstenerse.
- Uso de herramientas (tool-use) en flujos de varios pasos con respuestas intermedias del entorno.
- Razonamiento sobre politicas de flags, conjuntos de canales y minimos antes de aceptar un resultado.
- Capacidades multilingues: no disponible (no declaradas en la model card).
- Capacidades de vision o audio: no disponibles; el modelo no consume arrays de EEG.
- Modo thinking: no disponible.

## Casos de uso

- Planificacion de analisis espectral en investigacion EEG: dado un protocolo experimental y metadatos de la grabacion, el adaptador elige el contraste y los canales adecuados y delega el calculo en la herramienta v4, lo que reduce la variabilidad entre analistas.
- Evaluacion de agentes con tool calling en dominios cientificos: sirve como banco de pruebas para medir si un modelo de 4B puede completar tareas de planificacion con herramientas frente a un base sin ajuste (69/72 frente a 7/72 en los ensayos sinteticos).
- Automatizacion de informes de potencia alfa: el adaptador genera la llamada a la herramienta y devuelve el cambio en dB firmado, integrable en un pipeline que registre el recibo del analisis.
- Control de calidad y abstención: en casos ambiguos o fuera de protocolo, el modelo puede abstenerse con una razon, lo que permite construir filtros que descarten analisis no validos antes de publicar resultados.
- Estudio de transferencia de fraseo: util para investigar si un adaptador pequeno generaliza a peticiones reformuladas (65/72 en el desafio congelado) y para comparar con modelos hosted como GPT-5.4 o Claude Sonnet 4.6 en los controles del autor.
- Investigacion sobre escritura de consultas: los adaptadores suplementarios del research kit exploran la generacion de SQL sobre inventarios de caracteristicas, con resultados de 141/144 en pares sinteticos y 0/180 en pares grabados, lo que ilustra los limites de la transferencia.

## Benchmarks y rendimiento

| Evaluacion | Halo-eeg-alpha (semilla 42) | Base Qwen3-4B-Instruct-2507 | Adaptador anterior |
|---|---|---|---|
| 24 grabaciones sinteticas, 72 pares, completados via herramientas | 69/72 | 7/72 (53/72 con recuperacion JSON) | 59/72 |
| Runs semilla 43 y 44 sobre grabaciones originales | 62/72 y 72/72 | no disponible | no disponible |
| Desafio congelado, 48 peticiones reformuladas | 65/72 | 55/72 (con recuperacion JSON) | 63/72 |
| Eleccion correcta de ambos planes en 66/72 pares | 66/72 | no disponible | 66/72 |
| EEG en reposo externo (LEMON, 24 participantes) | 72/72 | 46/72 (con recuperacion JSON) | 71/72 |
| Adaptador SQL suplementario, pares sinteticos | 141/144 | no disponible | no disponible |
| Adaptador SQL suplementario, pares grabados | 0/180 | no disponible | no disponible |

Un contraste invertido fallo bajo las tres semillas. La muestra efectiva es de 24 grabaciones. Los controles hosted se generaron con GPT-5.4 y Claude Sonnet 4.6 mediante OpenRouter, con ajustes de decodificacion distintos a los runs locales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parametros; en fp16 requiere aproximadamente 8 GB y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque no se especifican cuantizaciones oficiales del adaptador.
- GPU recomendadas: A100 o H100 para evaluacion a gran escala; RTX 4090 o RTX 3090 suficientes para inferencia del base en fp16.
- Cabe en GPU de consumo: si, el base de 4B cabe en tarjetas con 8 GB o mas en fp16 y en 6 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base Qwen3-4B-Instruct-2507 y aplicar el adaptador; compatible con frameworks PEFT, vLLM y TGI previa fusion o carga del adaptador. La evaluacion oficial se ejecuta con `python -m projects.eeg.transfer_study.judge` en un host Docker con una sola GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-eeg-alpha | 4B (base) + LoRA r64 | no disponible | 69/72 sintetico; 65/72 reformulado; 72/72 LEMON | Apache-2.0 | Adaptador en HF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 7/72 sintetico; 53/72 con recuperacion JSON; 46/72 LEMON | Apache-2.0 | Modelo completo en HF |
| Adaptador anterior de Halo | 4B (base) + LoRA | no disponible | 59/72 sintetico; 63/72 reformulado; 71/72 LEMON | Apache-2.0 | Adaptador en HF |
| GPT-5.4 (hosted) | no disponible | no disponible | solo controles hosted, sin comparacion directa | propietaria | OpenRouter |
| Claude Sonnet 4.6 (hosted) | no disponible | no disponible | solo controles hosted, sin comparacion directa | propietaria | OpenRouter |

## Limitaciones y advertencias

- El modelo no consume arrays de EEG; solo planifica y llama a herramientas. No interpreta formas de onda.
- Un plan erroneo puede devolver un numero plausible; es obligatorio validar direccion, conjunto de canales, politica de flags, minimos y recibos antes de aceptar un resultado.
- Limitado al protocolo de herramienta espectral v4; no cubre otros protocolos ni versiones.
- Sin validacion clinica: uso exclusivamente de investigacion.
- La muestra efectiva de evaluacion es de 24 grabaciones sinteticas, con un unico run SFT de 64 actualizaciones; los resultados no permiten atribuir mejoras a cambios individuales del dataset o del presupuesto.
- Un contraste invertido fallo bajo las tres semillas, lo que indica fragilidad en al menos un caso del protocolo.
- Los adaptadores SQL suplementarios generaron consultas ejecutables con nombres de caracteristica incorrectos y resolvieron 0/180 pares grabados; los programas generados deben tratarse como texto no confiable y puntuarse solo en el contenedor offline documentado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el autor advierte de numeros plausibles ante planes erroneos; no se cuantifica la tasa de alucinacion fuera de los conjuntos evaluados.
- Restricciones de licencia: el adaptador es Apache-2.0, pero al distribuir un modelo fusionado debe conservarse la atribucion y licencia del base Qwen3-4B-Instruct-2507 (Apache-2.0). Los datos de origen conservan sus propios terminos.
- Idiomas soportados no declarados; el rendimiento en idiomas distintos del ingles no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazumah/halo-eeg-alpha
- Dataset: https://huggingface.co/datasets/kazumah/halo-eeg-alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit fijado del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Writeup interactivo: https://huggingface.co/spaces/kazumah/halo-eeg-alpha
- Codigo y evaluacion: https://github.com/kazumah1/halo/tree/ft-hf-eeg
- Guia de evaluacion (JUDGE.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/JUDGE.md
- Runs de entrenamiento (REPLICATION.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/REPLICATION.md
- Desafio de lenguaje y control de planificacion (BLIND.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/BLIND.md
- Research kit (RESEARCH.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/RESEARCH.md
- EEG en reposo externo (LEMON.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/LEMON.md
- Controles hosted (NATIVE_SCORE.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/NATIVE_SCORE.md
- Respuestas directas (DIRECT_RESULTS.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/DIRECT_RESULTS.md
- Escritura de consultas (PROGRAM_RESULTS.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/PROGRAM_RESULTS.md
- Variacion de ejemplos y etiquetas (VARIED.md): https://github.com/kazumah1/halo/blob/ft-hf-eeg/agent-docs/eeg/transfer-study/VARIED.md
- Licencia Apache-2.0: https://huggingface.co/kazumah/halo-eeg-alpha/blob/main/APACHE-2.0.txt
