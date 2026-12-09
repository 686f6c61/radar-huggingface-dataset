# 0xemkey/robotics-llama-46m-from-scratch

## Resumen

Robotics-Llama-46M es un checkpoint de lenguaje causal con arquitectura Llama de 46,15 millones de parametros, entrenado integramente desde inicializacion aleatoria por el desarrollador independiente Mehmet Kara (0xemkey). No es un modelo de proposito general ni un producto listo para produccion: es un artefacto de investigacion disenado para medir empiricamente el suelo de capacidad parametrica necesario para generar codigo de robotica con multiples restricciones simultaneas.

El modelo emplea un tokenizador BPE byte-level propio de 16.384 entradas, 12 capas, dimension de modelo 512 y atencion con GQA (8 cabezas de consulta, 4 de clave/valor) sobre una ventana de contexto de solo 512 tokens. Se entrena en FP16 con AdamW, cosine schedule y regularizacion agresiva (dropout de tokens de entrada del 5%, dropout de atencion de 0.1, label smoothing de 0.05).

Su relevancia es metodologica, no funcional: el autor documenta un resultado negativo. La perplejidad de validacion converge limpiamente (val_loss 1.3403, ppl 3.82) y el modelo alcanza un 9,1% de Pass@1 en HumanEval, pero obtiene 0/24 en el benchmark ART v1 de generacion de codigo robotico con restricciones multiples, con solo un 25% de validez sintactica. La conclusion publicada es que ~46M de parametros desde cero resultan insuficientes para esa tarea, lo que convierte al checkpoint en una referencia de cota inferior util para disenar experimentos de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 46.150.144 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en FP16/BF16 segun checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | All Rights Reserved, solo investigacion no comercial (license_name: all-rights-reserved-non-commercial); la model card menciona Apache 2.0 de forma contradictoria |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de configuracion: 12 capas, d_model = 512, d_ff = 1536, 8 cabezas de consulta y 4 de clave/valor (GQA), tokenizador BPE byte-level de 16.384 entradas entrenado desde cero, tamano de repositorio 0.2 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con el bloque Llama clasico (RMSNorm, SwiGLU en la MLP, atencion con GQA). Con 12 capas y d_model 512, la relacion d_ff/d_model es de 3x, mas ajustada que el 8/3 habitual de Llama, lo que explica el recuento compacto de 46,15M de parametros. La ventana de contexto de 512 tokens es muy reducida y condiciona por completo los casos de uso posibles.

El entrenamiento parte de inicializacion aleatoria, sin pesos preentrenados de ningun modelo base, con un tokenizador nuevo de 16.384 entradas. Se usa FP16 con mixed precision, AdamW con betas (0.9, 0.95) y weight decay 0.1, cosine schedule de 6e-4 a 6e-5, dropout de tokens de entrada del 5%, dropout de atencion de 0.1, label smoothing de 0.05 y early stopping sobre la mejor perdida de validacion. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset (que el autor mantiene privado por defecto) ni si hubo fases de RLHF o DPO; por el tipo de artefacto, todo apunta a preentrenamiento puro supervisado. No se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto causal basica en ingles tecnicamente orientado, limitada a secuencias de hasta 512 tokens.
- Generacion de codigo de tamano pequeno: obtiene 9,1% de Pass@1 en HumanEval y 8,5% en EvalPlus (HumanEval+), siempre en modo greedy.
- Generacion de codigo de robotica simple en terminos sintacticos: 6 de 24 muestras de ART v1 compilan, aunque ninguna satisface las restricciones funcionales del benchmark.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-paso fiable.
- Capacidades multilingues no documentadas; el tokenizador byte-level es teoricamente agnostico al idioma, pero no hay evaluacion al respecto.
- No dispone de modo thinking, vision ni audio.
- Su valor practico es como linea base negativa y como referencia de cota de capacidad, no como generador de codigo utilizable.

## Casos de uso

- Referencia de cota inferior en experimentos de escalado: sirve para comparar curvas de perdida y de Pass@1 frente a modelos de 100M, 500M y 1B parametros entrenados con el mismo pipeline, aislando el efecto del tamano.
- Validacion de pipelines de entrenamiento desde cero: al converger limpiamente (ppl 3.82), permite verificar que el bucle de entrenamiento, el tokenizador y la evaluacion funcionan antes de escalar a modelos mayores.
- Estudio de tokenizadores byte-level pequenos: su vocabulario de 16.384 entradas y su comportamiento en codigo permiten analizar el compromiso entre compresion y cobertura en dominios tecnicos.
- Reproduccion de resultados negativos en generacion de codigo robotico: util para grupos que quieran replicar el hallazgo de ART v1 con recursos minimos (0,2 GB de pesos, una sola GPU consumer).
- Docencia e investigacion sobre limites de capacidad: ejemplo didactico de como un modelo puede tener buena perplejidad y aun asi fallar por completo en una tarea con restricciones multiples.
- Pruebas de infraestructura de inferencia: su tamano minimo permite validar despliegues con transformers, text-generation-inference o endpoints compatibles sin coste de GPU significativo.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion con requisitos de calidad, contexto largo o licencia comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| Validation loss / perplejidad | 1.3403 / 3.82 |
| ART v1 Pass@1 | 0,0% (0/24) |
| ART v1 validez sintactica | 25,0% (6/24) |
| HumanEval greedy @1 / Pass@10 | 9,1% / 17,7% |
| EvalPlus (HumanEval+) greedy @1 / Pass@10 | 8,5% / 16,5% |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks de conocimiento general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (unos 92 MB de pesos mas cache de activaciones), y del orden de 25-50 MB en cuantizaciones de 4 bits si se generan.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia puntual; tambien cabe en T4 y en instancias gratuitas de Colab.
- Cabe holgadamente en cualquier GPU consumer y en la mayoria de entornos integrados con suficiente memoria.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el repo incluye el tag endpoints_compatible), y conversion a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera throughput muy alto y latencia de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robotics-Llama-46M | 46,15M | 512 | Desde cero, dominio robotica | All Rights Reserved (no comercial) | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Preentrenado generalista | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Preentrenado generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5B | 32.768 | Preentrenado en codigo | Apache 2.0 | Hugging Face |

La comparacion es estructural, no de rendimiento: no hay resultados cruzados publicados entre este modelo y las alternativas en los mismos benchmarks dentro de la informacion disponible. La diferencia clave es que las alternativas parten de corpus masivos y contextos mucho mayores, mientras que este checkpoint es un experimento controlado de capacidad minima.

## Limitaciones y advertencias

- Resultado negativo documentado: 0/24 en ART v1, por lo que no genera codigo robotico funcional con restricciones multiples.
- Ventana de contexto de solo 512 tokens, insuficiente para la mayoria de tareas reales de codigo o conversacion.
- Perplejidad baja no implica utilidad: el modelo puede producir texto superficialmente plausible y fallar en correccion funcional.
- Riesgo alto de alucinacion en APIs, librerias y firmas de funciones, dado el escaso volumen de conocimiento almacenable en 46M de parametros.
- Vocabulario propio de 16.384 entradas: no es compatible con tokenizadores de Llama estandar, lo que complica la reutilizacion de herramientas y prompts existentes.
- Licencia restrictiva: prohibido el uso comercial, el despliegue de pago y la redistribucion de pesos sin licencia escrita del autor; la model card contiene una contradiccion al mencionar Apache 2.0 en una seccion y All Rights Reserved en otra, que debe resolverse con el autor antes de cualquier uso.
- Dataset de entrenamiento privado y no documentado, lo que impide auditar sesgos o procedencia de datos.
- Idiomas soportados no declarados; no hay evaluacion multilingue.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no apto para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xemkey/robotics-llama-46m-from-scratch
- Demostracion en vivo: https://0xemkey.github.io/robotics-llm-tuning-and-harness/
- Repositorio GitHub: https://github.com/0xemkey/robotics-llm-tuning-and-harness
- Perfil GitHub del autor: https://github.com/0xemkey
- Perfil Hugging Face del autor: https://huggingface.co/0xemkey
- Perfil X del autor: https://x.com/0xemkey
