# aretaic/Gemma-4-E4B-Chef-V3-LoRA

## Resumen

Gemma-4-E4B-Chef-V3-LoRA es un adaptador LoRA de dominio culinario desarrollado por el usuario aretaic sobre el modelo base google/gemma-4-E4B-it. Se trata de un ajuste fino ligero (34,88 millones de parametros entrenables, un 0,44 % de los 7,94 mil millones del modelo base) orientado a mejorar la precision en temperaturas de cocinado, indicaciones sensoriales y resolucion practica de problemas de cocina, todo ello en modo completamente offline.

El adaptador se distribuye en dos formatos: pesos PEFT estandar en safetensors (r=16, alpha=32, dropout=0,05) para uso con la libreria peft de Hugging Face, y un fichero GGUF de 66,57 MiB con 516 tensores listo para cargarse con la opcion --lora de llama.cpp sobre una cuantizacion Q4_K_M del modelo base (4,64 GiB en disco). El entrenamiento se realizo integramente en CPU en BF16, con un coste de 0 dolares en cloud, 86,4 minutos de tiempo de reloj y un pico de 19,79 GiB de RAM.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino de bajo coste y totalmente local sobre un modelo de ~8B, con un conjunto de datos muy reducido (225 ejemplos, 3 epocas, 87 pasos de optimizador) que produce mejoras medibles en un rubric culinario automatizado de N=15. Es, por tanto, un ejemplo practico de especializacion de dominio con recursos minimos y de despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | 34.881.536 (adaptador); modelo base: 7,94B |
| Parametros activos | no disponible (el modelo base no se documenta como MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible para el adaptador; los ejemplos de uso emplean -c 4096 |
| Tipos de cuantizacion | adaptador en F16 (GGUF) y safetensors; base recomendada Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT) y GGUF (516 tensores, 66,57 MiB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico aplicado unicamente a las capas de lenguaje del modelo base: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. La configuracion es r=16, alpha=32 y dropout=0,05, lo que da 34,88 millones de parametros entrenables sobre los 7,94 mil millones del modelo base (0,44 %). El entrenamiento se ejecuto en CPU en precision BF16, con un pico de 19,79 GiB de RAM y 86,4 minutos de tiempo total, sin coste de cloud.

El dataset consta de 225 ejemplos, con 3 epocas y 87 pasos de optimizador. La progresion de la perdida fue 2,899 en la inicializacion, 1,862 al final de la primera epoca (paso 29), 1,183 al final de la segunda (paso 58) y 0,795 al final de la tercera (paso 87), una reduccion del 73 %. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el unico mecanismo destacable es la posibilidad de desactivar el modo de razonamiento del modelo base mediante los parametros --reasoning off y --reasoning-budget 0 en llama.cpp.

## Capacidades

- Generacion de texto especializada en cocina: temperaturas exactas en grados Celsius y Fahrenheit, indicaciones sensoriales (textura, aroma, color) y consejos practicos de rescate de platos.
- Razonamiento culinario de dominio: sustituciones de ingredientes, ajustes de tecnica y correccion de errores en preparaciones.
- Gestion de restricciones alimentarias: el rubric evalua respuestas limpias ante alergias (4/5 en el conjunto completo, 3/3 en los prompts nuevos mas dificiles).
- Capacidades heredadas del modelo base Gemma 4 E4B it: generacion de texto general, conversacion multi-turno y, presumiblemente, las del modelo instruct original (no detalladas en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador se usa con el razonamiento desactivado en los ejemplos.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan vision ni audio; el unico modo especial mencionado es el control del razonamiento del modelo base.

## Casos de uso

- Asistente de cocina offline en local: el adaptador se carga con llama.cpp sobre una base Q4_K_M de 4,64 GiB y responde a consultas culinarias sin conexion, lo que permite desplegarlo en un portatil o en un servidor domestico sin dependencia de APIs externas.
- Resolucion de problemas de reposteria: dado que el rubric mide menciones exactas de temperatura y senales sensoriales, el modelo es adecuado para diagnosticar fallos como un bizcocho que se desmorona en el centro o un chocolate que se corta, indicando temperaturas y tiempos concretos.
- Planificacion de menus con restricciones alergenicas: el adaptador mejora la limpieza de respuestas ante alergias (3/3 en prompts nuevos dificiles), por lo que sirve para generar recetas sin frutos secos, mariscos o gluten con sustituciones explicitas y temperaturas de seguridad.
- Formacion y divulgacion culinaria: puede generar explicaciones tecnicas con referencias sensoriales (punto de caramelizacion, temperatura de pull en carnes) utiles para contenido educativo o guiones de video.
- Prototipado de recetas para cocinas profesionales: con temperaturas exactas como 54-56 grados C de pull temp o 160 grados C de horneado, el modelo ayuda a estandarizar fichas tecnicas de plato.
- Chatbot de atencion al cliente para una marca de electrodomesticos de cocina: al ejecutarse en un llama-server local con -c 4096, puede gestionar conversaciones multi-turno sobre uso de hornos, freidoras o robots de cocina sin enviar datos a terceros.
- Evaluacion de tecnicas de cocina en entornos educativos: el rubric automatizado permite comparar respuestas del modelo base y del adaptador para medir la calidad de las indicaciones culinarias.

## Benchmarks y rendimiento

Los datos proceden de una evaluacion local automatizada con N=15 prompts culinarios, ejecutada en una AMD Radeon 8060S con Vulkan, cuantizacion Q4_K_M, temperatura 0,3, semilla 42 y 2,51 s de arranque del servidor.

| Metrica | Gemma 4 E4B base | Gemma 4 E4B Chef v3 | Delta |
|---|---:|---:|---:|
| Menciones exactas de grados C/F (total / prompts) | 46 (7/15) | 66 (8/15) | +43 % |
| Cobertura de indicaciones de temperatura/calor | 67 % (10/15) | 80 % (12/15) | +13 pp |
| Indicaciones sensoriales (total / media por prompt) | 35 (2,33) | 48 (3,20) | +37 % |
| Prompts nuevos de alergias duras resueltos limpiamente | 2/3 | 3/3 | +1 |
| Todos los prompts de alergias resueltos limpiamente | 4/5 | 4/5 | 0 |
| Salidas truncadas (finish=length) | 2/15 | 0/15 | -2 |
| Throughput (AMD Radeon 8060S Vulkan) | 52,96 tok/s | 52,85 tok/s | ~0 % de sobrecarga |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en Q4_K_M ocupa 4,64 GiB en disco; el adaptador GGUF anade 66,57 MiB. La huella en memoria depende del contexto configurado (los ejemplos usan -c 4096) y del backend.
- GPU recomendadas: cualquier GPU con al menos 6-8 GiB de VRAM para la base Q4_K_M con contexto moderado; el autor valido el funcionamiento en una AMD Radeon 8060S integrada con Vulkan.
- Cabe en GPU de consumo: si, en tarjetas con 8 GiB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) usando Q4_K_M; en configuraciones de 6 GiB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server con --lora), y la via PEFT con safetensors sobre el modelo base en BF16 (requiere bastante mas memoria, no cuantificada en la informacion).
- Latencia y throughput: 52,85 tok/s medidos en AMD Radeon 8060S con Vulkan a Q4_K_M, practicamente identico al modelo base (52,96 tok/s), es decir, sin sobrecarga medible por el adaptador. El arranque del servidor fue de 2,51 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Chef-V3-LoRA (este) | 34,88M adaptador sobre base de 7,94B | no disponible (ejemplos a 4096) | Cocina, offline, LoRA | gemma | Hugging Face (PEFT + GGUF) |
| google/gemma-4-E4B-it (base) | 7,94B | no disponible | Proposito general instruct | gemma | Hugging Face |
| Alternativas culinarias de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores culinarios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las sustituciones de alergenos deben verificarse manualmente en casos de alergias graves: el rubric solo alcanza 4/5 en el conjunto completo y hay un fallo documentado con carne de vacuno.
- La evaluacion se basa en un rubric automatizado muy pequeno (N=15) y con una diferencia de max_tokens entre versiones (420 para v3 frente a 360 para la base), lo que limita la comparabilidad y la significacion estadistica.
- El adaptador solo modifica las capas de lenguaje; las capacidades del modelo base fuera de cocina no se ven mejoradas y podrian degradarse ligeramente en dominios ajenos.
- Riesgo de alucinacion inherente al modelo base en datos numericos (temperaturas, tiempos) y en recomendaciones de seguridad alimentaria; no debe usarse como unica fuente en contextos profesionales de hosteleria.
- Idiomas soportados no documentados; el entrenamiento y la evaluacion se realizaron en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia gemma: el uso comercial esta sujeto a los terminos de la licencia de Google Gemma, que incluyen restricciones de uso aceptable y obligaciones de atribucion.
- El adaptador depende del modelo base google/gemma-4-E4B-it; no es un modelo autonomo y requiere descargar la base (4,64 GiB en Q4_K_M).
- No se documentan resultados en benchmarks estandar, por lo que no es posible comparar su rendimiento general con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/Gemma-4-E4B-Chef-V3-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
