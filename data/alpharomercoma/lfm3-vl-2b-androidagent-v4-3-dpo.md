# alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-dpo

## Resumen

LFM3-VL-2B-AndroidAgent-v4.3-dpo (renombrado por su autor como `LFM3-VL-2B-MobileAgent-Dev-DPOAllMistakes`) es un modelo vision-lenguaje de 1.918 millones de parametros derivado de la familia LiquidAI LFM3-VL-2B, especializado en actuar como agente de uso de telefono Android. El modelo recibe una captura de pantalla y un objetivo en lenguaje natural y emite una unica accion JSON (clic, scroll, input de texto, apertura de app, etc.) con coordenadas normalizadas en una rejilla 0-1000. Lo publica el desarrollador independiente alpharomercoma dentro del proyecto ExperimentalMachines.

Tecnicamente es un ajuste fino del checkpoint `experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory`, al que se le aplica un paso de DPO (Direct Preference Optimization) a nivel de paso sobre los 4.163 errores propios del modelo. La torre de vision y el proyector se mantienen congelados; solo se entrena un adaptador LoRA en el lado del lenguaje (r64/alpha128) que despues se fusiona en los pesos. La arquitectura base es un transformer multimodal con codificador de vision y contexto de alrededor de 720 tokens de imagen por captura.

Su relevancia es principalmente metodologica y de transparencia: el autor documenta publicamente un **resultado negativo**. El modelo fallo su puerta de calidad offline (precision de paso en AndroidControl cayo de 0,732 a 0,545) y el propio autor recomienda no usarlo en produccion, sino como referencia reproducible de un experimento de DPO que degrada tipos de accion completos. Es, por tanto, un caso de estudio de alineacion de agentes GUI mas que un modelo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL) con torre de vision + proyector + LLM; ajuste fino LoRA fusionado |
| Parametros totales | 1.918.181.888 (aprox. 1,92 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra explicita; historial de texto limitado a los ultimos 8 pasos y una captura por paso (aprox. 720 tokens de imagen) |
| Tipos de cuantizacion | GGUF 4-bit (Q4_K_M con proyector de vision) publicado por el autor; safetensors en precision completa en el repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B), etiquetada como `other` |
| Formato de pesos | safetensors (transformers) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje de aproximadamente 2B parametros y un proyector que alinea ambos espacios. En este checkpoint concreto, el autor congela la torre de vision y el proyector y aplica un LoRA exclusivamente de lenguaje (r64, alpha128) que luego fusiona en los pesos. El entrenamiento es un DPO a nivel de paso con beta 0,1, combinado con un 0,5 de SFT sobre el paso preferido.

El dataset de preferencias se construye de forma auto-referencial: el checkpoint OwnHistory decodifica de forma greedy sus propias filas de entrenamiento y, alli donde su accion es incorrecta segun el scorer de AndroidControl, se forma un par (paso humano como preferido, paso propio como rechazado). Se excluyen las filas con `wait` humano y no se usa entorno, modelo profesor ni datos de benchmark. El resultado son 4.163 pares de preferencia. Como documenta el autor, 3.039 de esos pares eran clics o inputs de texto genericos erroneos y `wait` solo aparecia en el lado rechazado, lo que provoco que el DPO colapsara esos tipos de accion en toda la distribucion.

## Capacidades

- Percepcion de capturas de pantalla de Android y mapeo de elementos de interfaz a coordenadas normalizadas 0-1000.
- Generacion de una unica accion estructurada en JSON por paso: `click`, `long_press`, `input_text`, `scroll`, `open_app`, `navigate_back`, `navigate_home`, `keyboard_enter`, `wait`, `answer` y `status`.
- Razonamiento breve en modo thinking mediante etiquetas think con una intencion corta antes de la accion.
- Seguimiento de objetivos en lenguaje natural con historial de los ultimos 8 pasos en texto.
- Finalizacion de tareas mediante `answer` (respuesta a preguntas) o `status` (`complete`/`infeasible`).
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling generico ni de function calling fuera del esquema de acciones predefinido.

## Casos de uso

- **Reproduccion de experimentos de alineacion de agentes GUI**: util para investigadores que quieran replicar el efecto de un DPO sobre errores propios y comprobar la degradacion documentada en tipos de accion como `open_app` o `scroll`.
- **Estudio de resultados negativos en publicaciones**: sirve como referencia citada en articulos sobre riesgos de DPO auto-generado, ya que el autor aporta metricas antes/despues y harness de evaluacion publico.
- **Pruebas de regresion de pipelines de evaluacion**: el modelo y su scorer de AndroidControl permiten validar que un harness de evaluacion de agentes moviles detecta correctamente caidas de precision.
- **Investigacion sobre sesgos de distribucion en preferencias**: permite analizar como la sobrerrepresentacion de clics genericos en los pares de preferencia afecta al comportamiento final del agente.
- **Desarrollo de agentes moviles en entorno controlado**: solo en laboratorio y con cuentas de prueba, para comparar contra el modelo recomendado `LFM3-VL-2B-MobileAgent`.
- **Docencia sobre evaluacion offline frente a online**: ilustra la diferencia entre superar una puerta offline (terminal `complete` 0,885) y fallar la precision de paso, un caso didactico de metricas engañosas.

## Benchmarks y rendimiento

| Metrica offline | OwnHistory (base) | DPOAllMistakes | Umbral |
|---|---|---|---|
| Precision de paso high-level en AndroidControl | 0,732 | 0,545 | >= 0,712 (falla) |
| Precision terminal `complete` | 0,738 | 0,885 | >= 0,70 |
| dev_answer | 0,868 | 0,875 | >= 0,848 |

Desglose de degradacion por tipo de accion: `open_app` cae de 0,95 a 0,16; `wait` de 0,59 a 0,00; `scroll` de 0,62 a 0,16. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El modelo no fue evaluado online.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): en torno a 4 GB para los pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 8 GB o mas.
- Cuantizacion GGUF Q4_K_M publicada por el autor: reduce el peso a aproximadamente 1,2-1,5 GB, apto para GPUs de consumo con 4-6 GB de VRAM.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; en datacenter, A100/H100 no son necesarias para este tamano.
- Cabe holgadamente en GPU de consumo; tambien puede ejecutarse en CPU via llama.cpp con la version GGUF, a costa de mayor latencia.
- Opciones de despliegue: transformers (libreria original), llama.cpp/Ollama con el GGUF, y servidores compatibles con `endpoints_compatible`; vLLM y TGI no estan confirmados para esta arquitectura con codigo personalizado (`custom_code`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; depende del backend y de la resolucion de la captura (hasta 880x880 px, aprox. 720 tokens de imagen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de paso AndroidControl | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-AndroidAgent-v4.3-dpo (este) | 1,92B | No disponible (8 pasos de historial) | 0,545 (falla) | LFM Open License v1.0 | Desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory | 1,92B | Igual | 0,732 | LFM Open License v1.0 | Desarrollo, reproducible |
| LFM3-VL-2B-MobileAgent (Main) | 1,92B | Igual | No disponible en esta ficha | LFM Open License v1.0 | Recomendado por el autor |
| LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes | 1,92B | Igual | No disponible en esta ficha | LFM Open License v1.0 | Correccion propuesta del fallo |

No se dispone de datos de benchmarks de modelos de otros autores (por ejemplo, agentes GUI de 2B de otras familias) en la informacion proporcionada para una comparacion cruzada rigurosa.

## Limitaciones y advertencias

- **Modelo fallido y no recomendado por su propio autor**: no supera la puerta offline de precision de paso (0,545 frente a umbral 0,712) y no ha sido evaluado online.
- Degradacion severa de tipos de accion completos (`open_app`, `wait`, `scroll`), lo que puede provocar comportamientos erroneos sistematicos.
- Solo admite objetivos en ingles; no hay soporte multilingue.
- Memoria limitada a los ultimos 8 pasos en texto y una unica captura por paso; sin memoria visual mas alla de la pantalla actual.
- Riesgo alto de alucinacion en coordenadas y en la eleccion de apps instaladas, especialmente con interfaces no vistas en entrenamiento.
- No debe usarse de forma desatendida en telefonos con cuentas reales, mensajes o pagos, tal como advierte el autor.
- Licencia LFM Open License v1.0: revisar condiciones de uso comercial antes de cualquier despliegue; el modelo hereda restricciones de LiquidAI.
- Sesgos de distribucion en el dataset de preferencias (sobrerrepresentacion de clics genericos) que se traducen en sesgos de comportamiento.
- Requiere `custom_code` y confianza en el codigo remoto del repo para cargarse con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-dpo
- Modelo base (OwnHistory): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Correccion propuesta (DPOStopMistakes): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes
- Version GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOAllMistakes-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Modelo base original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
