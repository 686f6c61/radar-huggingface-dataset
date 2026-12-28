# Jarbas/Flint-v1.1-NVFP4-Basalt

## Resumen

Flint-v1.1-NVFP4-Basalt es una conversión de formato del modelo Flint 1.1 de RecursiveSI, empaquetada como un único fichero `.basalt` para el motor de inferencia Basalt, diseñado específicamente para GPU NVIDIA Blackwell. El modelo original es un transformer de arquitectura MoE (mixture of experts) cuantizado en NVFP4, y esta versión reorganiza los pesos para que encajen en 16 bits sin pérdida de precisión efectiva, manteniendo la licencia Apache-2.0 del original.

La relevancia de esta ficha es limitada y conviene ser explícito: el fichero no funciona con ninguna release pública de Basalt. Requiere una rama concreta del repositorio de Jarbas (`flint-1.1`) cuyo pull request fue cerrado sin fusionar por los mantenedores de `jesdga95/basalt`, que no planean añadir nuevos modelos. Además, la propia model card declara que la página, el conversor y el código del motor fueron escritos por un modelo de lenguaje (Claude Opus 5.6) sin revisión humana, y que solo una persona probó el modelo manualmente en una RTX 5090.

El interés técnico está en el formato: un único fichero de 22,9 GB (21,4 GiB) que permite ejecutar todos los expertos en una tarjeta de 32 GB junto a un contexto de 262.144 tokens, con velocidades de generación de en torno a 376-392 tokens por segundo en una RTX 5090 limitada a 600 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun la seccion de velocidad de la model card) |
| Tipos de cuantizacion | NVFP4 (valores NVFP4 reagrupados, sin redondeo adicional) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 22,9 GB / 21,4 GiB), generado a partir de un GGUF NVFP4 y del embedding BF16 del modelo original |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo original Flint 1.1 más allá de las etiquetas `moe` y `nvfp4`, ni aporta datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí detalla es el proceso de conversión: el fichero se construye a partir de dos fuentes públicas, el GGUF `Flint-v1.1-NVFP4.gguf` de `ggml-org/Flint-v1.1-GGUF` y el embedding de tokens en BF16 de `RecursiveSI/flint-v1.1-nvfp4`.

La modificación de pesos es explícita y acotada: los valores NVFP4 se reagrupan sin volver a redondearse. Para cada experto enrutado, la escala de la proyección `up` se divide por 1.024 y la escala de la proyección `down` se multiplica por 1.024. El producto se mantiene idéntico y los valores internos pasan a caber en 16 bits. No hay innovaciones de decodificación especulativa: la model card indica que no hay drafter porque la release no lo incluye.

## Capacidades

- Generación de texto, en modo conversación, texto estructurado y prosa.
- Bloque de razonamiento y plantilla de chat de la release, expuestos a través de la API del servidor.
- Llamadas a herramientas (tool calls), según la model card del servidor Basalt.
- API compatible con OpenAI y con Anthropic.
- Procesamiento de prompts de hasta 16.384 tokens medidos en el benchmark de velocidad, con ventana declarada de 262.144 tokens.
- Solo texto: la model card indica explícitamente que no hay capacidades multimodales.
- No se documentan capacidades multilingües ni modo de visión o audio.

## Casos de uso

- Evaluación de formatos de cuantización: el caso más realista hoy es usar este fichero como referencia para comparar la fidelidad de NVFP4 frente a BF16, aprovechando las métricas de divergencia KL y ratio de perplejidad que publica el autor.
- Investigación sobre motores de inferencia para Blackwell: sirve para probar el motor Basalt en la rama `flint-1.1` y medir rendimiento en tarjetas de 32 GB con contextos muy largos.
- Procesado de documentos extensos en una sola tarjeta: con 262.144 tokens de contexto y todos los expertos residentes en 32 GB, es viable ingerir contratos, informes o bases de código completas sin trocear.
- Generación de texto estructurado en local: la model card reporta 376 tokens por segundo en texto estructurado, lo que permite generar JSON o formularios en flujos internos de una sola máquina.
- Asistente conversacional de uso personal o interno: 391 tokens por segundo en conversación sobre una RTX 5090 lo hace utilizable en tiempo real para un usuario.
- Banco de pruebas de APIs compatibles con OpenAI y Anthropic: el servidor de Basalt expone ambas interfaces, útil para validar clientes y plantillas de chat antes de pasar a producción.
- Reproducción de benchmarks de cuantización: las cifras publicadas (417 conversaciones, 266.380 tokens puntuados) permiten replicar la comparación contra una referencia vLLM con pesos BF16.

## Benchmarks y rendimiento

Velocidad medida con `basalt-bench` en una RTX 5090 con límite de 600 W:

| Prueba | Tokens por segundo |
|---|---:|
| Lectura de prompt de 16.384 tokens | 16.930 |
| Escritura, conversación | 391 |
| Escritura, texto estructurado | 376 |
| Escritura, prosa | 392 |

Calidad frente al modelo BF16, con la suite de Basalt (417 conversaciones, 266.380 tokens puntuados) contra una referencia vLLM con pesos BF16:

| Medida | Resultado |
|---|---:|
| Divergencia KL media | 0,0444 ± 0,0015 |
| Misma primera elección | 93,14 ± 0,15 % |
| Ratio de perplejidad | 1,0389 ± 0,0016 |

La model card advierte que estas cifras comparan el fichero con el modelo original y no evalúan la calidad de las respuestas del modelo. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 22,9 GB (21,4 GiB); la model card afirma que todos los expertos caben en una tarjeta de 32 GB junto a un contexto de 262.144 tokens.
- GPU recomendadas: NVIDIA Blackwell, en concreto RTX 5090 (única configuración probada). El formato NVFP4 y el motor Basalt están orientados a esta generación.
- No hay datos sobre ejecución en GPU consumer de gama anterior ni en A100/H100; el requisito de NVFP4 apunta a Blackwell.
- Despliegue: exclusivamente mediante el motor Basalt, compilando la rama `flint-1.1` de `JarbasAl/basalt`, y arrancando con `bin/basalt serve flint-v1.1-nvfp4.basalt`. No hay soporte en vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Latencia y throughput: 16.930 tokens/s de prefill y 376-392 tokens/s de generación en RTX 5090 a 600 W.
- Sistema operativo: solo Linux x64, según la sección de límites.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE cuantizado en NVFP4 para Blackwell) ni cifras de rendimiento en tareas que permitan una comparación honesta. El único punto de referencia citado es el propio modelo original en BF16 servido con vLLM, frente al cual se miden la divergencia KL (0,0444) y el ratio de perplejidad (1,0389).

## Limitaciones y advertencias

- El fichero no funciona con ninguna release pública de Basalt. Requiere la rama `flint-1.1` de `JarbasAl/basalt`; el pull request correspondiente (`jesdga95/basalt#5140`) fue cerrado sin fusionar porque los mantenedores no planean añadir nuevos modelos. Esto lo invalida para producción tal como está.
- La model card, el conversor y el código del motor fueron escritos por Claude Opus 5.6 sin revisión humana. Solo una persona probó el modelo manualmente en una RTX 5090.
- Solo texto y una única tarjeta. No hay drafter, por lo que no hay decodificación especulativa.
- Probado únicamente en Linux x64 con RTX 5090.
- Los datos de arquitectura, parámetros, idiomas y entrenamiento del modelo original no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible; las métricas publicadas miden fidelidad de cuantización, no calidad de respuestas.
- Licencia Apache-2.0, la misma del modelo original; Recursive creó y entrenó Flint 1.1 y este repositorio solo cambia el formato del fichero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter experimental y no validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jarbas/Flint-v1.1-NVFP4-Basalt
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Versión NVFP4 del original: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- GGUF de referencia: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Rama necesaria: https://github.com/JarbasAl/basalt/tree/flint-1.1
- Pull request cerrado: https://github.com/jesdga95/basalt/pull/5140
