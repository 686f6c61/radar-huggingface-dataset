# konnosena/nemochonk-nano-ja-mtp-drafter

## Resumen

NemoChonk-Nano Japanese MTP Drafter es un conjunto de pesos auxiliares para decodificacion especulativa, publicado por el usuario konnosena, que se acopla al modelo objetivo NemoChonk-Nano-95B-A7B-Preview. No es un modelo autonomo: contiene una capa MTP (multi-token prediction) y una proyeccion que alimenta el paso de borrador con estados ocultos extraidos de dos bloques del modelo objetivo (denominada `mtp_fc_3tap`). Su funcion es acelerar la generacion autoregresiva proponiendo dos tokens por paso de verificacion en lugar de uno.

El paquete pesa 0,2 GB y almacena 26 tensores en BF16 con escalas de cuantizacion en FP32, derivados de la capa MTP del modelo base y refinados mediante destilacion sobre texto generado por el propio modelo: unos 7,2 millones de tokens y 380 pasos de optimizador, con predominio de japones y una mezcla menor de ingles, codigo y conversaciones con uso de herramientas. Ademas incluye un vocabulario reducido de 32.768 identificadores de token del tokenizador para la cabeza de borrador.

Es relevante porque la decodificacion especulativa permite reducir la latencia en modelos MoE grandes sin alterar la distribucion de salida del modelo objetivo, y porque el paquete esta ajustado especificamente para japones. Su principal restriccion practica es que solo lo carga un motor modificado de vLLM del mismo autor (pensado para una NVIDIA GB10); vLLM estandar y Transformers no lo soportan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa MTP (multi-token prediction) con proyeccion de estados ocultos de dos bloques del modelo objetivo (`mtp_fc_3tap`) |
| Parametros totales | No disponible (26 tensores, fichero de 220 MB) |
| Parametros activos | No aplica: es un drafter, no un MoE completo (el objetivo es un A7B de 95B) |
| Longitud de contexto | No disponible (depende del modelo objetivo) |
| Tipos de cuantizacion | Pesos en BF16 con escalas de cuantizacion en FP32; no se documentan cuantizaciones GGUF/INT del drafter |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license_name: mistral-5-ecosystem`) |
| Formato de pesos | safetensors (`nemochonk-nano-ja-mtp-drafter.safetensors`, 26 tensores, 220 MB) mas `draft_vocab_32k.json` |

## Arquitectura y entrenamiento

El drafter no replica el modelo objetivo: reutiliza la capa MTP de NemoChonk-Nano-95B-A7B-Preview y le anade una proyeccion que toma estados ocultos de dos bloques del target para alimentar el paso de borrador. En tiempo de carga, los tensores del fichero sustituyen a los tensores MTP del checkpoint base con el mismo nombre, de modo que los pesos completos del modelo objetivo siguen siendo necesarios. La cabeza reducida opera sobre 32.768 identificadores de token extraidos del tokenizador del modelo, lo que abarata el calculo del borrador.

El entrenamiento se organizo en etapas previas de fine-tuning que incorporaron la proyeccion y, para esta version, una destilacion adicional sobre texto generado por el propio NemoChonk-Nano-95B-A7B-Preview: principalmente japones, con algo de ingles, codigo y conversaciones de tool use, en un total aproximado de 7,2 millones de tokens durante 380 pasos de optimizador. El motor que lo integra (una vLLM modificada para GB10) emite dos tokens de borrador por paso con una sola peticion en curso y uno cuando hay entre 2 y 12 peticiones simultaneas.

## Capacidades

- Generacion de borradores de dos tokens por paso para decodificacion especulativa sobre NemoChonk-Nano-95B-A7B-Preview.
- Reduccion de la latencia de decodificacion sin modificar la distribucion de salida del modelo objetivo.
- Ajuste especifico para japones, con soporte secundario de ingles, codigo y conversaciones con tool calling.
- Gestion adaptativa del numero de tokens borrador segun la concurrencia (2 tokens con 1 peticion, 1 token con 2 a 12 peticiones).
- Cabeza de borrador reducida a 32.768 tokens del tokenizador del modelo, para menor coste por paso.
- No genera texto por si mismo ni es utilizable como modelo de inferencia independiente.
- No soporta vision, audio ni modos de razonamiento propios.

## Casos de uso

- Servicio de generacion en japones de baja latencia: el drafter alcanza un E[L]@K2 de 1,953 sobre el conjunto de validacion japones, lo que reduce el numero de pasos del modelo objetivo por token emitido en un chatbot o asistente en japones.
- Despliegue en un nodo individual GB10: con el motor del autor y este drafter, la decodificacion monousuario ronda los 88 tok/s, adecuado para prototipos en una sola maquina.
- Atencion al cliente multi-turno bilingue ja/en: el E[L]@K2 medio de 1,852 sobre las siete validaciones mantiene la aceleracion tambien en ingles (1,918 y 1,737 en los dos conjuntos) y en prompts largos (1,730), escenarios tipicos de conversaciones multi-turno.
- Generacion asistida de codigo en japones: la validacion de codigo registra 1,859, por lo que sigue siendo rentable acelerar completions y explicaciones de codigo con instrucciones en japones.
- Agentes con llamada a herramientas: el conjunto de tool use obtiene 1,860, lo que permite acelerar bucles de agente que alternan llamadas a funciones y respuestas en japones o ingles.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: al publicar las cifras E[L]@K2 por conjunto con temperatura 1 y la configuracion exacta del motor, sirve como referencia reproducible para medir el impacto de un drafter MTP frente a un drafter independiente.
- Ajuste y destilacion sobre salida propia del modelo: la composicion del dataset (texto autogenerado, mezcla ja/en/codigo/tool use) es un ejemplo documentado de destilacion de drafter con datos del target.

## Benchmarks y rendimiento

El autor publica la longitud esperada de aceptacion E[L]@K2 (tokens producidos por cada pasada del modelo objetivo con dos tokens de borrador, incluyendo el token adicional del target), medida offline a temperatura 1 sobre conjuntos de validacion reservados de texto generado por el modelo.

| Conjunto de validacion | E[L]@K2 |
|---|---:|
| Japones | 1,953 |
| Ingles | 1,918 |
| Japones, conjunto 2 | 1,908 |
| Uso de herramientas | 1,860 |
| Codigo | 1,859 |
| Ingles, conjunto 2 | 1,737 |
| Prompts largos | 1,730 |
| Media de los 7 conjuntos | 1,852 |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el drafter no altera la calidad del modelo objetivo. El unico dato de rendimiento del sistema es el throughput de decodificacion monousuario de aproximadamente 88 tok/s en una GB10 con este drafter.

## Requisitos de hardware

- VRAM del drafter: el fichero de pesos ocupa 220 MB en BF16; el consumo real depende del modelo objetivo NemoChonk-Nano-95B-A7B-Preview, que debe estar cargado.
- GPU recomendada segun el autor: una NVIDIA GB10, entorno para el que esta desarrollado el motor de referencia.
- Cabe en GPU de consumo solo si el modelo objetivo cabe; el drafter en si no es el cuello de botella.
- Opciones de despliegue: exclusivamente el motor del autor en github.com/konnosena/nemochonk-gb10-engine (una vLLM modificada). vLLM estandar y Transformers no cargan este fichero. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 88 tok/s en decodificacion monousuario con el drafter sobre una GB10; no se publican latencias por token ni throughput bajo carga concurrente mas alla de la regla de 1 token de borrador con 2 a 12 peticiones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Carga en motores estandar |
|---|---|---|---|---|---|
| NemoChonk-Nano Japanese MTP Drafter (este) | Capa MTP drafter para NemoChonk-Nano-95B-A7B-Preview | 220 MB (26 tensores) | No disponible | Mistral 5 Ecosystem Open-Weight License | No (solo motor modificado de vLLM del autor) |
| Drafter MTP de NemoChonk-Nano-95B-A7B-Preview | Capa MTP original del modelo base | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Parcialmente, segun el soporte de MTP del motor |
| Drafters EAGLE / EAGLE-3 | Drafter de decodificacion especulativa independientes | 0,1-1 GB tipicos | Depende del target | Diversas licencias abiertas | Si en vLLM y SGLang |
| Drafters ngram o prompt lookup | Metodo sin modelo de borrador | 0 | N/A | N/A | Si en vLLM y otros |

La comparativa cuantitativa con EAGLE y EAGLE-3 no esta disponible en la informacion proporcionada; el autor solo reporta sus propias cifras de aceptacion.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a NemoChonk-Nano-95B-A7B-Preview y sustituyendo los tensores MTP de ese checkpoint.
- Solo lo carga el motor modificado de vLLM del autor; no hay integracion en vLLM estandar, Transformers, SGLang, llama.cpp ni Ollama.
- Las cifras de aceptacion se midieron offline a temperatura 1 sobre texto generado por el propio modelo; en produccion con muestreo distinto o dominio ajeno al entrenamiento la aceptacion puede ser menor.
- Sesgos: al destilarse sobre texto autogenerado por el modelo base, el drafter hereda los sesgos y el estilo de ese modelo en japones e ingles.
- La licencia es fuente de riesgo en produccion: si el usuario o sus afiliados operan un negocio de Model-as-a-Service o superan mil millones de dolares de ingresos agregados en cualquier periodo de 12 meses consecutivos, necesitan una licencia comercial separada de Mistral. La exencion cubre pruebas internas, evaluacion y benchmarking temporal sin acceso de terceros.
- Se exige redistribuir `LICENSE` y `NOTICE` junto con los pesos.
- El modelo se entrega "as is", sin garantia de ningun tipo.
- Es trabajo comunitario no oficial, sin afiliacion ni respaldo de Mistral AI.
- No hay soporte documentado de cuantizacion del drafter ni de contextos de longitud especifica.

## Enlaces

- Hugging Face: https://huggingface.co/konnosena/nemochonk-nano-ja-mtp-drafter
- Motor de despliegue (vLLM modificada para GB10): https://github.com/konnosena/nemochonk-gb10-engine
- Fichero de pesos: `nemochonk-nano-ja-mtp-drafter.safetensors` (SHA-256 `46d7c39db10e81f66a4d0c835c914964a24467e976183f1970aff80ee00abced`)
- Vocabulario de borrador: `draft_vocab_32k.json` (SHA-256 `b0eeeb856b7bfce2b1fc86af71e89e64588a24d811b5055a677c2f2fdcf4586f`)
- Licencia: `LICENSE` en el repositorio de Hugging Face (Mistral 5 Ecosystem Open-Weight License)
- Aviso de atribucion: `NOTICE` en el repositorio de Hugging Face
