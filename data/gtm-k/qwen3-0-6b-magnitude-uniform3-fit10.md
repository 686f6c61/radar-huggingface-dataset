# gtm-k/Qwen3-0.6B-magnitude-uniform3-fit10

## Resumen

Qwen3-0.6B-magnitude-uniform3-fit10 es un paquete experimental de cuantizacion mixta derivado de Qwen/Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`) publicado por el usuario gtm-k como artefacto del estudio "Protected Weights". No es un checkpoint estandar de Transformers: los pesos estan almacenados en un formato propio de codigos, mascaras y palabras BF16 protegidas, y requieren un decodificador en Python con NumPy para reconstruir el modelo en BF16 denso antes de su uso.

El paquete aplica una receta concreta: cada fila de las matrices de atencion y feed-forward se divide en grupos de 128 pesos; los k pesos de mayor valor absoluto de cada grupo se conservan exactos en BF16 y el resto se codifica en siete niveles uniformes tras diez actualizaciones fijas de escala. El resultado ocupa un 28,70 % menos (1.083.167.713 bytes frente a 1.519.182.365), pero incumple uno de los tres limites fijados por el estudio: la perplejidad en WikiText-2 sube un 5,77 % frente al limite del 5 %. Es relevante como evidencia reproducible de una linea de investigacion en cuantizacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (modelo base); pesos almacenados en formato propio de cuantizacion mixta |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta: pesos protegidos en BF16 exacto (29,42 % de los pesos objetivo) y resto en codigo uniforme de 7 niveles etiquetado como "3-bit"; 8,0746 bits por peso objetivo y 14,5379 bits por parametro en el paquete completo |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (pesos derivados de Qwen3-0.6B y codigo del decodificador) |
| Formato de pesos | Formato propio: 311 ficheros de tensores con codigos, mascaras, palabras BF16 protegidas y escalas, mas `manifest.json`; el decodificador genera safetensors BF16 densos |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer de la familia Qwen3 de Alibaba Cloud. Sobre ese modelo base no se ha realizado ningun entrenamiento adicional: el paquete solo reempaqueta los pesos. La transformacion afecta a las matrices de atencion y feed-forward, que se segmentan en grupos de 128 pesos por fila; dentro de cada grupo se protegen los k pesos de mayor magnitud en BF16 y se cuantiza el resto a siete niveles uniformes con diez iteraciones de ajuste de escala. Las embeddings, la cabeza de salida y las normalizaciones quedan intactas.

El estudio original evalua el paquete tras decodificarlo de vuelta a BF16 denso con un protocolo fijado. El decodificador (`hf32_decoder.py`) solo requiere Python 3.11 y NumPy, verifica el hash del estado decodificado contra un ancla publicada en `manifest.json` y tarda unos 31 segundos en un portatil. El propio estudio reconoce limitaciones metodologicas: una sola familia de modelos (Qwen3), un unico scorer fijado, conjuntos de test usados durante todo el estudio, un selector elegido tras los primeros resultados en 0.6B y ausencia de comparacion con SpQR y SqueezeLLM.

## Capacidades

- Las capacidades son las heredadas de Qwen3-0.6B tras reconstruir los pesos; el paquete no anade capacidades nuevas.
- Generacion de texto en el modelo base, sujeta a la degradacion medida por la cuantizacion (perplejidad +5,77 % en WikiText-2).
- Razonamiento y matematicas: no evaluados en la informacion proporcionada para este paquete.
- Generacion de codigo: no evaluada en la informacion proporcionada.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Reproduccion de investigacion en cuantizacion: decodificar el paquete y repetir las metricas de WikiText-2 y ARC-Easy bajo el protocolo del estudio para verificar el resultado publicado.
- Comparacion de recetas de cuantizacion: usar este artefacto como baseline frente al preset HQQ de 8 bits, que a 8,25 bits por peso objetivo cumplio los tres limites del estudio.
- Experimentos academicos sobre pesos protegidos por magnitud: analizar el impacto de distintas reglas de seleccion de k en grupos de 128 pesos.
- Evaluacion de decodificadores propios: el formato incluye `manifest.json` con hashes por fichero y del estado decodificado, util para validar implementaciones alternativas del decodificador.
- Docencia y formacion tecnica: ilustrar el compromiso entre tamano de descarga y degradacion de calidad con cifras medidas y verificables.
- Pruebas de integracion en pipelines de investigacion: el decodificador solo necesita Python 3.11 y NumPy, lo que simplifica su ejecucion en entornos aislados.

## Benchmarks y rendimiento

Resultados del propio estudio, medidos con un protocolo fijado tras decodificar a BF16 denso y comparados contra el modelo original en la misma GPU:

| Metrica | Original | Este paquete | Limite fijado | Cumple |
|---|---:|---:|---|---|
| Perplejidad WikiText-2 | 18,1736 | 19,2229 (ratio 1,0577) | ratio <= 1,05 | No |
| ARC-Easy, aciertos de 2.376 | 1.335 | 1.378 (+1,81 puntos) | cambio >= -2 puntos | Si |
| Tamano del paquete (bytes) | 1.519.182.365 | 1.083.167.713 (-28,70 %) | menor que el original | Si |

El intervalo de confianza del texto fijo de ARC-Easy va de -0,01 a +4,14 puntos e incluye cero. El estudio no evaluo velocidad de inferencia ni ahorro de memoria de la forma empaquetada: solo se mide el ahorro de descarga.

## Requisitos de hardware

- VRAM estimada: no medida en el estudio para la forma empaquetada. Tras decodificar a BF16 denso, el modelo ocupa aproximadamente 1,5 GB de pesos (tamano del paquete original), mas estado de inferencia; con cuantizacion estandar posterior de Qwen3-0.6B a 8 o 4 bits el consumo se reduce a partir de esa referencia.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para inferencia en BF16 del modelo 0.6B; no hay datos especificos del paquete.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0.6B; no se dispone de mediciones concretas por tarjeta.
- Opciones de despliegue: el paquete no carga directamente en vLLM, llama.cpp, Ollama ni TGI. Requiere ejecutar `hf32_decoder.py` para generar safetensors BF16 densos y, a partir de ahi, usar el stack habitual de Transformers o vLLM del modelo base. El decodificador necesita Python 3.11 y NumPy y tarda unos 31 segundos en un portatil.
- Latencia y throughput: no disponibles; el estudio no midio velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-0.6B magnitude+uniform3 fit10) | 0.6B (bits objetivo 8,07) | No disponible | 19,2229 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (original) | 0.6B | No disponible | 18,1736 | Apache 2.0 | Hugging Face |
| Preset HQQ 8 bits sobre Qwen3-0.6B (referencia del estudio) | 0.6B (8,25 bits por peso objetivo) | No disponible | No disponible; cumplio los tres limites del estudio | No disponible | No disponible como enlace |
| gtm-k/Qwen3-32B-magnitude-uniform3-fit10 | 32B | No disponible | Ratio 1,074 (+7,4 %) en el estudio | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete incumple el limite de perplejidad fijado por el estudio (5,77 % frente a 5 %); la clase asignada por el estudio es "OUTSIDE".
- No es un checkpoint estandar de Transformers: requiere decodificacion con un script propio antes de poder usarse y no carga en herramientas convencionales.
- La etiqueta "3-bit" solo describe el codigo de los pesos cuantizados; el 29,42 % de los pesos objetivo permanece en 16 bits y el paquete completo ocupa 14,5379 bits por parametro.
- El estudio no midio velocidad de inferencia ni ahorro de memoria; el beneficio se limita a un fichero de descarga mas pequeno.
- Un preset estandar HQQ de 8 bits cumplio los tres limites a un coste de almacenamiento casi identico (8,25 frente a 8,07 bits por peso objetivo).
- Evidencia limitada: una sola familia de modelos, un scorer fijado, test sets usados durante todo el estudio y selector elegido tras ver los resultados en 0.6B.
- No se ejecutaron comparaciones con SpQR ni SqueezeLLM; el estudio no reclama novedad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; son los del modelo base Qwen3-0.6B, agravados por la degradacion medida.
- El decodificador es codigo del Hub: conviene revisarlo antes de ejecutarlo. El manifiesto excluye `README.md`, `LICENSE` y `.gitattributes`, por lo que el procedimiento del autor los mueve o elimina antes de decodificar.
- Idiomas soportados no disponibles en la informacion; no hay garantia documentada de cobertura multilingue.
- Licencia Apache 2.0 en pesos y codigo, pero el uso en produccion no esta respaldado por evaluaciones de calidad distintas de las citadas.

## Enlaces

- Hugging Face: https://huggingface.co/gtm-k/Qwen3-0.6B-magnitude-uniform3-fit10
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del estudio: https://github.com/gtm-k/protected-weights
- Paper del estudio: https://github.com/gtm-k/protected-weights/blob/main/paper/paper.md
- Paquete hermano de 32B: https://huggingface.co/gtm-k/Qwen3-32B-magnitude-uniform3-fit10
- Scorecard del estudio: https://raw.githubusercontent.com/gtm-k/protected-weights/main/docs/img/scorecard.png
