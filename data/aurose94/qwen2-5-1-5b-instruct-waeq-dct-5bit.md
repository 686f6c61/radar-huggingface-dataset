# auRose94/Qwen2.5-1.5B-Instruct-waeq-dct-5bit

## Resumen

Qwen2.5-1.5B-Instruct-waeq-dct-5bit es una versión comprimida del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen, publicada por el usuario independiente auRose94. No se trata de una cuantización convencional (GPTQ, AWQ o GGUF), sino de una codificación de los pesos como ecuaciones: cada página de 512 pesos se representa mediante una transformada discreta del coseno (DCT) por bloques de 16x16 seguida de una curva de cuantiles de Chebyshev de grado 7, con coordenadas empaquetadas a 5 bits. El resultado se almacena en un archivo propietario `.waeq` de 0,96 GiB gestionado por la librería waeq v0.3.0.

El modelo resuelve un problema de almacenamiento y huella de carga: reduce el checkpoint original en FP16 unas 3,05 veces (5,25 bits por parámetro) manteniendo una perplejidad de 3,9001 frente a 3,7470 del original en la evaluación del autor, con un coseno de logits de 0,9816 y un 89,2 % de coincidencia top-1. Es relevante para quienes necesitan servir un modelo pequeño en entornos con almacenamiento limitado o quieren experimentar con representaciones alternativas de pesos.

La arquitectura subyacente es la del Qwen2.5-1.5B-Instruct original: un transformer decoder-only de 1,54 mil millones de parámetros con 32.768 tokens de contexto. Conviene subrayar que esta ficha describe un artefacto experimental con muy poca validación (cero descargas y cero likes en el momento de la consulta) y validación exclusivamente en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con pesos codificados como ecuaciones (DCT por bloques + curvas de Chebyshev) |
| Parametros totales | 1,54 mil millones (1.54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no se explicita en la model card) |
| Tipos de cuantizacion | Codificacion propietaria waeq a 5,25 bits por parametro (bloques DCT 16x16, coordenadas de 5 bits); no compatible con GPTQ/AWQ/GGUF |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5, que soporta principalmente ingles y chino, pero no se declaran en esta ficha) |
| Licencia | Apache 2.0 (obra derivada de Qwen2.5-1.5B-Instruct; el codigo waeq es MIT) |
| Formato de pesos | `.waeq` (`v2_hybrid_dct16_5b.waeq`, 0,96 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atención de múltiples cabezas con consultas agrupadas (GQA), RoPE y normalización RMSNorm, entrenado por Alibaba Qwen sobre un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante instrucciones y preferencias. Esta ficha no aporta detalles adicionales sobre el entrenamiento del modelo base.

La innovación de esta versión es puramente de representación de pesos. Cada página de 512 coeficientes se transforma mediante una DCT ortonormal por bloques de 16x16, y cada página resultante se aproxima con una curva monótona de cuantiles de Chebyshev de grado 7 cuyas coordenadas se empaquetan a 5 bits. Además, el archivo incluye 7 grupos de trayectorias de profundidad (una trayectoria continua por grupo de capas) y 142 tensores independientes. El codec se denomina `dct_block` y la trayectoria es una spline identidad (se conserva cada página real). No se usó compensación de error tipo GPTQ/AWQ ni datos de calibración: es cuantización round-to-nearest pura. Los pesos se materializan por capa en tiempo de ejecución, por lo que el ahorro es de almacenamiento y de huella de carga, no de ancho de banda de memoria por token.

## Capacidades

- Generación de texto e instrucciones en inglés (y presumiblemente chino, por herencia del modelo base; no verificado en esta ficha).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas elementales, con la calidad propia de un modelo pequeño.
- Soporte de tool calling y function calling heredado de Qwen2.5-1.5B-Instruct (no revalidado tras la codificación).
- Conversación multi-turno dentro de la ventana de contexto del modelo base.
- No soporta visión, audio ni modo thinking explícito.

## Casos de uso

- Prototipado de pipelines de generación de texto en entornos con almacenamiento muy restringido: el archivo de 0,96 GiB permite distribuir el modelo en dispositivos embebidos o contenedores pequeños donde un checkpoint FP16 de 3 GB no cabría.
- Investigación sobre representación de pesos: sirve como banco de pruebas para comparar codecs (el autor compara con el codec PCHIP) y para estudiar el impacto de la cuantización round-to-nearest sin calibración en la calidad del modelo.
- Servicio de chat ligero en CPU: la model card valida la inferencia en CPU en fp32, por lo que puede desplegarse en servidores sin GPU para tareas de baja concurrencia.
- Generación de texto auxiliar en herramientas de desarrollo (resúmenes de commits, descripciones de issues) donde la latencia no es crítica y el coste de almacenamiento importa.
- Educación y demos: permite mostrar en un portátil cómo se carga y ejecuta un modelo de 1,5B con un formato de pesos no convencional mediante la CLI de waeq.
- Verificación de integridad de checkpoints: el comando `waeq verify` compara cada página con el checkpoint original por coseno, útil en auditorías de artefactos derivados.

## Benchmarks y rendimiento

| Metrica | Fuente FP16 | Archivo waeq 5-bit | Ratio / diferencia |
|---|---:|---:|---:|
| Perplejidad (8 pasajes fijos, 1.006 tokens) | 3,7470 | 3,9001 | 1,041x |
| dNLL frente a la fuente | — | +0,040 ± 0,014 | — |
| Coseno de logits | — | 0,9816 | — |
| Coincidencia top-1 | — | 89,2 % | — |
| Comparación con codec PCHIP al mismo tamaño | — | −0,020 ± 0,015 nats | sin diferencia medida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación del autor se limita a 8 pasajes fijos y se ejecutó en CPU en fp32; el propio autor advierte que las diferencias inferiores a dos errores estándar deben leerse como "sin diferencia medida".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al materializarse los pesos por capa, el pico de memoria en inferencia se aproxima al de un modelo de 1,5B en la precisión de cómputo elegida (unos 3 GB en fp16, más KV cache).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) debería bastar para fp16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 6 GB, aunque la model card no lo confirma.
- Despliegue: exclusivamente mediante la CLI de waeq (`waeq inspect`, `waeq generate`, `waeq verify`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la ruta de síntesis en GPU tiene test unitario pero aún no tiene cifras de rendimiento; toda la validación es en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Validacion |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 | safetensors | Apache 2.0 | Amplia, benchmarks publicos |
| Este artefacto (waeq DCT 5-bit) | 1,54B | 32.768 (heredado) | `.waeq` | Apache 2.0 | 8 pasajes, solo CPU |
| Qwen2.5-1.5B-Instruct en GGUF Q5_K_M | 1,54B | 32.768 | GGUF | Apache 2.0 | Estandar de la comunidad |

Frente a una cuantización GGUF de 5 bits, este artefacto ofrece un tamaño comparable (0,96 GiB) pero carece del ecosistema de herramientas (llama.cpp, Ollama) y de la validación comunitaria. Frente al original en FP16, ahorra aproximadamente 3,05 veces el espacio a costa de una pérdida de perplejidad del 4,1 %.

## Limitaciones y advertencias

- Cuantización round-to-nearest sin compensación de error ni datos de calibración: la pérdida de calidad puede ser mayor en otros dominios que en los 8 pasajes evaluados.
- Validación exclusivamente en CPU; el rendimiento en GPU no está medido y la pila ROCm del autor se describe como poco fiable.
- El ahorro es de almacenamiento y carga, no de ancho de banda por token: los pesos se materializan por capa en tiempo de ejecución.
- Conjunto de evaluación muy pequeño (1.006 tokens) y fijo; las diferencias por debajo de dos errores estándar no son concluyentes.
- Formato propietario `.waeq` sin soporte en frameworks estándar: requiere instalar waeq desde GitHub y no es interoperable con vLLM, llama.cpp u Ollama.
- Riesgo de alucinación y sesgos propios del modelo base de 1,5B, no reevaluados tras la codificación.
- Idiomas soportados no declarados en esta ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el código waeq es MIT y el artefacto es experimental (cero descargas en el momento de la consulta): no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen2.5-1.5B-Instruct-waeq-dct-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de waeq: https://github.com/auRose94/waeq
