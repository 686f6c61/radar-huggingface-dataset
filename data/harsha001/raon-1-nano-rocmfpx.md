# Harsha001/Raon-1-nano-ROCmFPX

## Resumen

Raon-1 nano es un modelo de lenguaje de 3.185.653.961 parámetros desarrollado por KRAFTON AI, orientado a conversación, seguimiento de instrucciones y tool calling en coreano e inglés. La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF de 8 bits publicada por el usuario Harsha001 bajo el nombre Raon-1-nano-ROCmFPX, que emplea el formato ROCmFPX (una variante de cuantización optimizada para hardware AMD y Vulkan, con foco en dispositivos tipo Strix Halo).

El interés de esta publicación es doble: por un lado, ofrece una alternativa de 8 bits que, según las mediciones del autor, iguala la calidad del Q8_0 estándar de llama.cpp (KL de 0.000341 frente a 0.000344) con un tamaño ligeramente menor (3.45 GB); por otro, documenta con transparencia que en este modelo concreto las cuantizaciones ROCmFPX de 6 y 4 bits son peores que las estándar, por lo que solo se publica el archivo de 8 bits. El modelo base tiene 3.1B parámetros, de los cuales aproximadamente 1.5B corresponden a una tabla de embeddings por capa.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de cuantización híbrida (mezcla de pesos estándar y ROCmFPX según el error medido) y porque el autor ha anunciado que los archivos se eliminarán en las próximas semanas, lo que convierte esta ficha en un registro documental de una publicación efímera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Raon-1 nano de KRAFTON AI); incluye cabeza de predicción multi-token (MTP) de una capa |
| Parametros totales | 3.185.653.961 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (valor empleado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | GGUF 8 bits (mezcla de Q8_0 estándar y ROCmFPX 8-bit en 23 pesos) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Raon-1-nano-Q8_0-ROCmFPX-mix.gguf`, 3.45 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 3.1B parámetros con una particularidad estructural destacable: alrededor de 1.5B de esos parámetros corresponden a una tabla de embeddings por capa, lo que reduce el coste computacional efectivo del resto de la red. Incorpora además una cabeza de predicción multi-token (MTP) de una sola capa, pensada para decodificación especulativa; en esta publicación dicha cabeza está presente en el archivo pero no fue probada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

El trabajo técnico de esta publicación se centra en la cuantización. El autor partió de un Q8_0 estándar y comparó cada peso con su versión ROCmFPX de 8 bits, conservando la variante ROCmFPX allí donde el error era menor: 23 pesos en total (la proyección de salida de atención en 16 capas y la proyección down del feed-forward en 7 capas). La medición se realizó con `llama-perplexity --kl-divergence` de llama.cpp contra un GGUF F16 convertido desde los pesos de KRAFTON, sobre 40 fragmentos de 512 tokens de wikitext-2 en inglés, tras expandir cada archivo a F16. La perplejidad resultante es 19.22 frente a 19.20 del F16. El autor advierte que el texto de evaluación es inglés, por lo que no dice nada directo sobre coreano ni sobre tool calling.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Seguimiento de instrucciones (instruction following).
- Tool calling / function calling, según la model card del modelo base.
- Razonamiento aritmético y de sentido común básico: en pruebas cortas en CPU con decodificación greedy respondió correctamente a 17 x 23 = 391 y nombró Canberra como capital de Australia.
- Generación de código: escribió una función iterativa de Fibonacci correcta en Python en las pruebas del autor.
- Capacidad multilingüe limitada a coreano e inglés.
- Cabeza MTP de una capa incluida en el archivo (no probada), potencialmente útil para decodificación especulativa.

## Casos de uso

- Asistente conversacional en coreano e inglés: el modelo puede mantener diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para atención al cliente o asistentes integrados en aplicaciones bilingües coreano-inglés.
- Integración de tool calling en agentes ligeros: su tamaño de 3.1B permite ejecutarlo en hardware modesto mientras se delegan acciones a APIs externas mediante function calling.
- Despliegue en equipos con GPU AMD o dispositivos tipo Strix Halo: es precisamente el escenario para el que se diseñó el formato ROCmFPX, con soporte Vulkan y aceleración por GPU en `llama-server`.
- Prototipado rápido en local: al caber en 3.45 GB, se puede cargar en memorias unificadas o GPUs de gama media para pruebas de concepto sin infraestructura cloud.
- Generación de código asistida en entornos con restricciones de privacidad: al ejecutarse localmente, permite autocompletar y explicar fragmentos de Python sin enviar código a servicios externos.
- Evaluación de técnicas de cuantización: el repositorio sirve como caso de estudio reproducible de comparación KL entre formatos de cuantización sobre un modelo pequeño.
- Investigación en decodificación especulativa: la presencia de la cabeza MTP permite experimentar con esta técnica, aunque el autor no la haya validado.

## Benchmarks y rendimiento

| Metrica | Este archivo (ROCmFPX mix 8-bit) | Q8_0 estandar | ROCmFPX 8-bit completo | Q6_K estandar | ROCmFPX 6-bit | Q4_K_M estandar | ROCmFPX 4-bit (FP4) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tamano | 3.45 GB | 3.45 GB | 3.42 GB | 2.70 GB | 2.70 GB | 2.13 GB | 2.14 GB |
| KL a F16 | 0.000341 | 0.000344 | 0.000363 | 0.0034 | 0.0037 | 0.0197 | 0.0221 |
| Mismo token top que F16 | 98.90% | 98.95% | 98.84% | 96.2% | 95.8% | 91.7% | 91.2% |

Perplejidad del archivo: 19.22 (F16 de referencia: 19.20). El margen de error de la medición de KL es de aproximadamente ±0.000004, por lo que la diferencia con el Q8_0 estándar no es significativa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.5-4 GB para el archivo de 8 bits, más overhead del contexto (32.768 tokens incrementan el consumo de KV cache).
- GPU recomendadas: el formato está pensado para hardware AMD (ROCm) y Vulkan; el autor indica que no se ha probado aún en hardware AMD y solicita reportes de velocidad y calidad.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más de VRAM; también en sistemas con memoria unificada como Strix Halo.
- Opciones de despliegue: requiere compilar la rama `raon-1-nano` del repositorio HarshaVardhan3002/ROCmFPX; llama.cpp estándar y la rama de llama.cpp de KRAFTON no cargan este archivo porque 23 pesos usan el tipo ROCmFPX 8-bit. Comando de ejemplo: `llama-server -m Raon-1-nano-Q8_0-ROCmFPX-mix.gguf -ngl 99 -c 32768 --jinja`.
- Alternativa sin ROCmFPX: los GGUF oficiales de KRAFTON (Q8_0 con la misma calidad).
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Raon-1-nano-ROCmFPX (esta publicacion) | 3.19B | 32.768 | Apache-2.0 | Hugging Face, requiere ROCmFPX; archivos previstos para eliminacion | Cuantizacion 8-bit hibrida, calidad equivalente a Q8_0 |
| Raon-1-nano (KRAFTON AI) | 3.1B | no disponible | Apache-2.0 | Hugging Face (oficial) | Modelo base; GGUFs oficiales incluyen Q8_0, Q6_K, Q4_K_M |
| Raon-1-nano-gguf (KRAFTON AI) | 3.1B | no disponible | Apache-2.0 | Hugging Face (oficial) | Q8_0 estándar con KL 0.000344 y 98.95% de coincidencia de token top |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los archivos de este repositorio serán eliminados en una o dos semanas según el aviso del 13 de diciembre de 2026; el repositorio y el README se mantendrán como documentación.
- El autor indica explícitamente que el modelo no ha sido probado en hardware AMD; la velocidad y la calidad en ese hardware están sin verificar.
- No es una publicación oficial: todos los créditos del modelo corresponden a KRAFTON AI.
- Requiere una rama específica de ROCmFPX; no funciona con llama.cpp estándar ni con la rama de llama.cpp de KRAFTON.
- La evaluación de calidad se hizo únicamente con texto en inglés (wikitext-2), por lo que no hay evidencia directa sobre el rendimiento en coreano ni en tool calling.
- La cabeza MTP incluida en el archivo no fue probada.
- El modelo base solo soporta coreano e inglés; no hay capacidades multilingües más amplias documentadas.
- No se han publicado datos sobre sesgos, tasas de alucinación o robustez en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del formato ROCmFPX por separado.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Harsha001/Raon-1-nano-ROCmFPX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUFs oficiales de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Repositorio ROCmFPX (rama raon-1-nano): https://github.com/HarshaVardhan3002/ROCmFPX/tree/raon-1-nano
