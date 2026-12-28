# experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch

## Resumen
`experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch` es una distribucion cuantizada de `LiquidAI/LFM3-1.7B-Base`, publicada por el usuario `experimentalmachines` y empaquetada en formato ExecuTorch (`.pte`) para inferencia en CPU con el backend XNNPACK. El cambio principal respecto a la version previa del mismo autor es que la cache KV se almacena en 8 bits en lugar de 32, lo que reduce memoria y acelera la generacion en ventanas casi llenas. Los pesos de 4 bits son identicos a los del release `LFM3-1.7B-Base-ExecuTorch` con cache de 32 bits.

La relevancia practica es que ofrecen artefactos listos para Android y escritorio x86, con cinco variantes de ventana (2k, 4k, 8k, 16k y 32k tokens) y un peso de aproximadamente 1,24-1,27 GB por archivo. Segun el autor, la velocidad de escritura de respuestas es entre 1,2 y 3,4 veces mayor que con cache de 32 bits, con mayor ganancia en ventanas largas.

Se trata de un modelo base (no instruido) de 1.700 millones de parametros, por lo que no incorpora capacidades nativas de chat, tool calling detallado ni alineacion conversacional si no se le aplica un fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de LiquidAI/LFM3-1.7B-Base); no se detallan innovaciones arquitectonicas en la model card |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens (variable por archivo: 2.048, 4.096, 8.192, 16.384, 32.768) |
| Tipos de cuantizacion | Pesos 8da4w-gptq (4 bits de grupo 8) y cache KV en 8 bits (q8kv) |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada del modelo base |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) |

## Arquitectura y entrenamiento
El artefacto es una cuantizacion derivada de `LiquidAI/LFM3-1.7B-Base`. El autor emplea pesos de 4 bits con cuantizacion GPTQ (esquema `8da4w`), los mismos que en su release `LFM3-1.7B-Base-ExecuTorch` con cache KV en 32 bits. La modificacion especifica de este repositorio es cuantizar la cache KV a 8 bits, fijando la anchura de la cache dentro de cada archivo `.pte`, de modo que cada variante de ventana (2k-32k) tiene un binario independiente.

La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, porque se trata de una distribucion cuantizada y no de un entrenamiento nuevo. Los archivos se construyeron con ExecuTorch 1.5.1 y requieren esa version o superior, junto con los operadores personalizados de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. El autor indica que cinco de sus archivos de cache de 8 bits (de cinco familias de modelos) se ejecutaron tambien en 1.6.0 y 1.7.0 sobre x86.

## Capacidades
- Generacion de texto autoregresiva en CPU (XNNPACK) mediante el runtime de ExecuTorch.
- Soporte de ventanas de contexto configurables entre 2k y 32k tokens, segun el archivo elegido.
- Ejecucion en dispositivos Android y en x86 (escritorio/servidor modesto).
- Eficiencia de memoria: cache KV en 8 bits en lugar de 32.
- Modelo base: no dispone de modo chat ni de instrucciones por defecto; no se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento explicito mas alla de las propias de un LM base.
- Multilingue: no disponible (no se lista en la documentacion).

## Casos de uso
- Prototipado de LLM en Android: integrar el `.pte` en la app `openweights` o en ExecuServe (donde el nombre corto termina en `-q8kv`) para ejecutar generacion de texto local sin servidor.
- Aplicaciones de escritorio offline: usar la variante 2k o 4k para asistentes de autocompletado o resumen local en equipos x86 sin GPU.
- Pruebas de eficiencia de cache KV: emplear este release como referencia para medir memoria y latencia con cache de 8 bits frente a 32 bits en investigacion de inferencia on-device.
- Base para fine-tuning: al ser un modelo base de 1.7B, puede servir como punto de partida para adaptaciones especificas (LoRA, QLoRA) antes de cuantizar a ExecuTorch.
- Evaluacion de contexto largo en dispositivos: usar la variante 32k para tareas de resumen o recuperacion de informacion en documentos extensos sin salir del terminal.
- Benchmarking de runtime: comparar throughput y consumo de memoria en XNNPACK 1.5.1-1.7.0 frente a otros modelos cuantizados del mismo autor.
- Investigacion en despliegues de bajo consumo: escenario de servidor CPU con multiples instancias ligeras de 1.7B cuantizado a 4 bits con cache q8.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: el peso por archivo es de aproximadamente 1,24-1,27 GB; la memoria total dependera de la ventana seleccionada y del buffer de activaciones. No se han medido tiempos ni consumo en telefono.
- GPU recomendadas: no aplica la ruta GPU; el modelo esta compilado para CPU con XNNPACK.
- Cabe en hardware de consumo: si, en telefonos Android modernos y en cualquier equipo x86 con al menos 2 GB de RAM disponible para el binario mas cache.
- Opciones de despliegue: runtime de ExecuTorch 1.5.1 o superior (probado hasta 1.7.0 en x86), con los kernels cuantizados y `llama::custom_quantized_sdpa`; apps `openweights` (GitHub `alpharomercoma/openweights`) y ExecuServe.
- Latencia y throughput: segun el autor, en su estudio de cuatro modelos adicionales la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena; la lectura del prompt fue similar o algo menor. No hay mediciones publicadas para estos archivos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch | 1.7B | 2k-32k por archivo | ExecuTorch `.pte` (4-bit + q8 KV) | LFM 1.0 | Hugging Face |
| experimentalmachines/LFM3-1.7B-Base-ExecuTorch | 1.7B | Segun archivo (KV 32 bits) | ExecuTorch `.pte` | LFM 1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1.7B | Contexto del modelo base (no detallado) | Safetensors | LFM 1.0 | Hugging Face |

No disponible informacion sobre benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias
- Es un modelo base: no esta alineado para chat ni instrucciones; el uso conversacional requiere prompts adecuados o fine-tuning.
- Riesgo de alucinacion: no se documentan mitigaciones en la model card.
- Idiomas soportados no declarados; el rendimiento multilingue es desconocido.
- La licencia LFM 1.0 puede imponer restricciones y obligaciones especificas (incluida la de atribucion y condiciones de uso comercial); debe revisarse el archivo `LICENSE` antes de produccion.
- Los datos de calidad son limitados: el autor solo comparo 12 de 12 prompts de tool calling frente a la version con cache de 32 bits; no hay evaluacion amplia.
- La ejecucion depende de ExecuTorch 1.5.1 o superior y de los operadores personalizados; versiones inferiores no son compatibles.
- No se han publicado tiempos en telefonos; el rendimiento real en dispositivo dependera del SoC y de la ventana usada.
- Licencia de los artefactos: derivados del modelo base, bajo los mismos terminos; el repo incluye los ficheros de licencia originales sin modificar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Release con cache KV de 32 bits: https://huggingface.co/experimentalmachines/LFM3-1.7B-Base-ExecuTorch
- Estudio de cache KV en apps: https://experimentalmachines.org/experiments/kv-cache-apps/
- Runtime openweights: https://github.com/alpharomercoma/openweights
- Licencia: `LICENSE` incluida en el repositorio del modelo
