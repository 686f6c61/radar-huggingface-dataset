# kumar0609/Wyrel-Qwen2.5-Coder-14B-LoRA

## Resumen

Wyrel-Qwen2.5-Coder-14B-LoRA es un adaptador LoRA (PEFT) sobre el modelo Qwen2.5-Coder-14B-Instruct de Alibaba, desarrollado por el usuario kumar0609 en el contexto del proyecto Wyrel. Su proposito es especializar un modelo de codigo generico en la localizacion y correccion de bugs en disenos de hardware descritos en Verilog, una tarea de nicho dentro del dominio EDA (electronic design automation) donde los modelos generalistas rinden de forma limitada.

El adaptador se entrena sobre Wyrel, un conjunto de tareas de depuracion de circuitos autovalidado: cada bug esta respaldado por un testbench oculto que verifica si la correccion propuesta es funcionalmente correcta. Esto permite medir el exito de forma objetiva, no por similitud textual. Segun la model card, el adaptador eleva la tasa de bugs completamente corregidos del 38,0 % al 70,7 % en 300 tareas privadas reservadas, y del 39,6 % al 67,8 % en seis disenos nunca vistos en entrenamiento.

El modelo base aporta una ventana de contexto de 131 072 tokens y 14 700 millones de parametros en arquitectura transformer densa, aunque la model card no detalla especificaciones tecnicas adicionales. El adaptador es ligero (repo de 0,3 GB), se distribuye bajo licencia Apache-2.0 y esta pensado para integrarse via `peft` sobre los pesos originales de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-Coder-14B-Instruct |
| Parametros totales | 14 700 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131 072 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion estandar, no detallada en la card) |
| Idiomas soportados | no disponible (el modelo base soporta multiples lenguajes de programacion y lenguas naturales, no detallado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-14B-Instruct, un transformer decoder-only denso de 14 700 millones de parametros. La model card no describe la configuracion interna del base (numero de capas, dimension oculta, atencion), por lo que esos detalles deben consultarse en la ficha del modelo original de Qwen.

El entrenamiento consistio en un warm-up supervisado sobre 207 correcciones verificadas del split publico del dataset `kumar0609/wyrel`, restringido a tareas de menos de 6000 caracteres. Se uso LoRA con rango 16, alpha 32, 2 epocas y tasa de aprendizaje 1e-4, sobre una unica GPU NVIDIA A100 de 80 GB durante aproximadamente 30 minutos. El modelo recibe el diseno defectuoso con numeros de linea y responde con el formato `LINE <n>` seguido de la linea corregida. No se menciona RLHF, DPO ni decodificacion especulativa. La evaluacion se realizo con decodificacion greedy y una sola pasada.

## Capacidades

- Localizacion y correccion de bugs en codigo Verilog/RTL: identifica la linea defectuosa y propone la version corregida.
- Razonamiento sobre disenos de hardware: interpreta modulos, senales y logica secuencial/combinacional para diagnosticar fallos funcionales.
- Generacion de codigo de correccion en formato estructurado (`LINE <n>` + linea corregida).
- Depuracion guiada por testbench: el entrenamiento esta alineado con la nocion de que la correccion debe pasar verificacion funcional oculta.
- Capacidades heredadas del base Qwen2.5-Coder-14B-Instruct: generacion de codigo general, razonamiento, matematicas y soporte multilingue de programacion (no reentrenadas ni garantizadas por el adaptador).
- Tool calling y function calling: no disponible de forma especifica para este adaptador; el base lo soporta, pero la card no lo confirma tras el fine-tuning.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Depuracion automatizada de RTL en flujos de verificacion: el adaptador se integra en un pipeline que recibe un modulo Verilog con un fallo detectado por simulacion y devuelve la linea corregida, reduciendo el tiempo de triaje manual del ingeniero de verificacion.
- Asistente de correccion en entornos de CI de hardware: conectado a un runner que ejecuta testbenches, el modelo propone parches de una linea que se validan automaticamente antes de abrir un pull request en el repositorio de RTL.
- Formacion y onboarding de ingenieros de diseno: el modelo sirve como tutor que explica y corrige errores tipicos en ejercicios de Verilog, aprovechando su especializacion en bugs de mutacion de una linea.
- Generacion de casos de prueba de regresion: a partir de un diseno corregido, el modelo puede ayudar a redactar variantes que expongan el bug original, apoyandose en su conocimiento del dominio RTL.
- Preprocesado en herramientas EDA: integrado como paso previo a un linter o simulador formal, filtra y sugiere correcciones candidatas para revision humana, reduciendo el ruido de falsos positivos.
- Investigacion en agentes de codigo para hardware: sirve como componente de un agente multi-paso que localiza, corrige y valida bugs en disenos, con el testbench oculto como recompensa de verificacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, una sola ejecucion):

| Conjunto de evaluacion | Modelo base | Con adaptador |
|---|---|---|
| 300 tareas privadas reservadas | 38,0 % | 70,7 % |
| 6 disenos nunca vistos en entrenamiento | 39,6 % | 67,8 % |

La metrica es el porcentaje de bugs completamente corregidos que pasan el testbench oculto de Wyrel. La puntuacion de disenos no vistos proviene de un adaptador entrenado excluyendo esos seis disenos, por lo que mide transferencia y no memorizacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del adaptador: el adaptador en si ocupa ~0,3 GB; requiere cargar el modelo base completo (14 700 millones de parametros).
- En precision completa (bf16/fp16): aproximadamente 28-30 GB de VRAM, por lo que cabe en A100 40/80 GB, H100 y GPUs con 32 GB o mas (por ejemplo, RTX 5090).
- En cuantizacion de 8 bits: ~15-16 GB, cabe en RTX 4090 (24 GB) y A6000.
- En cuantizacion de 4 bits: ~8-9 GB, cabe en RTX 3090/4090, RTX 4080 y GPUs consumer de 12 GB o mas con margen ajustado.
- Despliegue: `transformers` + `peft` es el flujo documentado; para servir en produccion se puede fusionar el adaptador con el base y usar vLLM, TGI o llama.cpp (previa conversion a GGUF). Ollama es viable tras fusion y conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: 1x A100 80 GB, ~30 minutos (segun la card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wyrel-Qwen2.5-Coder-14B-LoRA | 14,7 B (base) + LoRA | 131 072 | Depuracion Verilog/RTL | Apache-2.0 | Hugging Face (2 descargas) |
| Qwen2.5-Coder-14B-Instruct | 14,7 B | 131 072 | Codigo general | Apache-2.0 | Hugging Face (ampliamente usado) |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (MoE, 2,4 B activos) | 128 000 | Codigo general | DeepSeek License | Hugging Face |
| CodeLlama-13B-Instruct | 13 B | 16 384 | Codigo general | Llama 2 License | Hugging Face |

El adaptador no compite en benchmarks generales de codigo: su ventaja es especifica en Verilog y su valor solo se materializa si se compara contra el base en tareas de depuracion RTL. Frente a alternativas generalistas, la licencia Apache-2.0 y el bajo coste de adaptacion (0,3 GB, 30 minutos de entrenamiento) son ventajas claras para equipos de hardware.

## Limitaciones y advertencias

- Los bugs del dataset son de una linea y generados por reglas de mutacion; los fallos reales pueden abarcar varias lineas o archivos, escenario no cubierto por el entrenamiento.
- Parte de la mejora procede de aprender el formato de respuesta; segun la card, el incremento conservador atribuible al adaptador es de 18 a 30 puntos, no los ~33 puntos brutos.
- No sustituye la firma de verificacion real: la propia card lo advierte explicitamente.
- Riesgo de alucinacion: puede proponer correcciones sintacticamente plausibles pero funcionalmente incorrectas; siempre debe validarse con simulacion.
- Entrenamiento limitado a tareas de menos de 6000 caracteres, lo que restringe su aplicacion a modulos pequenos.
- Idiomas soportados no documentados; el dominio es Verilog, no lenguaje natural.
- Modelo con muy poca traccion (2 descargas, 0 likes) y sin validacion externa independiente; tratar los resultados como preliminares.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base esta sujeto a su propia licencia (Apache-2.0, atribucion a Alibaba Cloud).
- No se documentan sesgos especificos; al ser un fine-tuning de dominio tecnico, el riesgo de sesgo social es bajo, pero el de sobreajuste al formato de Wyrel es alto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumar0609/Wyrel-Qwen2.5-Coder-14B-LoRA
- Dataset: https://huggingface.co/datasets/kumar0609/wyrel
- Proyecto Wyrel: https://wyrel.tech
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Contacto del autor: hello@wyrel.tech
