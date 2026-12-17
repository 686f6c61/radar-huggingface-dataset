# maxexcloo/qwen4-35b-a3b-unbound-radiance

## Resumen

`maxexcloo/qwen4-35b-a3b-unbound-radiance` es una conversión del modelo base `nokeepai/Qwen4-35B-A3B-Unbound` a un contenedor `.rad` para Radiance, un runtime de inferencia que expone una API compatible con `/v1/chat/completions`. El paquete incluye tanto los pesos cuantizados en formato IQ8R como un drafter DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) para decodificación especulativa, de modo que el contenedor se puede desplegar como un único artefacto autosuficiente.

El modelo subyacente es un Qwen4 de 35.000 millones de parámetros totales con arquitectura MoE y aproximadamente 3.000 millones de parámetros activos (la nomenclatura "A3B" del nombre indica parámetros activos), lo que lo sitúa en la categoría de modelos grandes con coste de inferencia reducido por token. La conversión está pensada para servidores que quieran servir el modelo con Radiance y aprovechar la decodificación especulativa sin gestionar por separado los pesos del drafter.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión publicado el 17 de diciembre de 2026, sin descargas ni valoraciones, y la información técnica disponible proviene casi exclusivamente de la model card del conversor. Los datos de entrenamiento, benchmarks y especificaciones detalladas del modelo original no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura "A3B"); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R (pesos principales); drafter DFlash2 incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), archivo `qwen4-35b-a3b-unbound-iq8r-df2.rad` de 58.201.735.168 bytes |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), inferida de la nomenclatura "35B-A3B" que indica 35.000 millones de parámetros totales y unos 3.000 millones activos por token. No se dispone de información sobre el número de expertos, la dimensión de las capas, el mecanismo de atención ni el esquema de enrutamiento. El modelo original fue desarrollado por el equipo de `nokeepai` y publicado como `Qwen4-35B-A3B-Unbound`, presumiblemente un fine-tune de la familia Qwen4.

El contenedor añade un drafter de decodificación especulativa, `RadixArk/Qwen4-35B-A3B-Dflash2`, que permite generar varios tokens candidatos por paso y verificarlos con el modelo principal, reduciendo la latencia de generación. La conversión se realizó con `rad-convert` a partir de la release BF16 del modelo base (revisión `504cf07`) y del drafter (revisión `cb9d9b2`), usando Radiance 2.10.0 y las recetas `qwen4-35b-a3b-df2.recipe` y `qwen4-35b-a3b-iq8r.recipe` con `--max-tok 1024`. Se verificó que una segunda conversión produjera un archivo idéntico byte a byte. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en formato conversacional mediante `/v1/chat/completions`, con plantilla de chat y tokenizador compatibles incluidos en el contenedor.
- Decodificación especulativa integrada mediante el drafter DFlash2, orientada a reducir la latencia en inferencia autoregresiva.
- Razonamiento y generación de código: capacidades esperables en un modelo Qwen4, aunque no documentadas en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Servicio de chat con API compatible con OpenAI: el contenedor `.rad` se carga en Radiance y expone `/v1/chat/completions`, de modo que aplicaciones existentes que usan el esquema de OpenAI pueden apuntar al endpoint sin cambios de cliente.
- Despliegue de bajo coste por token en servidores propios: al ser un MoE con unos 3.000 millones de parámetros activos, el coste computacional por token es mucho menor que el de un modelo denso de 35.000 millones, lo que lo hace adecuado para cargas de generación de texto de alto volumen.
- Reducción de latencia en generación interactiva: el drafter DFlash2 incluido permite decodificación especulativa, útil en asistentes de chat o autocompletado donde la latencia percibida importa.
- Evaluación de la cadena de herramientas Radiance: el artefacto sirve como caso de prueba reproducible (con conversión verificada byte a byte y SHA-256 publicado) para validar el pipeline `rad-convert` y el runtime en entornos de desarrollo.
- Generación de texto por lotes en pipelines internos: la API compatible con OpenAI facilita integrar el modelo en procesos de resumen, clasificación o extracción de información sin dependencias de proveedores externos.
- Base para fine-tuning o cuantizaciones adicionales: al estar bajo Apache 2.0 y proceder de una release BF16 documentada, el modelo puede servir como punto de partida para adaptaciones posteriores, siempre que se respeten los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ8R ocupa 58,2 GB, por lo que se necesita al menos esa cantidad de memoria de GPU (o memoria unificada) para cargar los pesos completos, más el overhead del runtime y del drafter.
- GPU recomendadas: GPU con 80 GB de VRAM (A100 80GB, H100 80GB) para cargar el contenedor completo con margen; en configuraciones de 48 GB o menos sería necesario dividir el modelo entre varias GPU o recurrir a cuantizaciones adicionales no incluidas en este repositorio.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB sin cuantización adicional o descarga parcial a memoria del sistema, lo que degradaría el rendimiento.
- Opciones de despliegue: Radiance 2.10.0 o superior (runtime nativo del formato `.rad`), con endpoint `/v1/chat/completions`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con DFlash2 debería mejorar la latencia respecto a la decodificación estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `maxexcloo/qwen4-35b-a3b-unbound-radiance` | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | `.rad` (Radiance) | Repo HF, 0 descargas |
| `nokeepai/Qwen4-35B-A3B-Unbound` | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | BF16 (presumiblemente safetensors) | Repo HF del modelo original |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Drafter de decodificación especulativa | no aplica | Apache 2.0 | no disponible | Repo HF del drafter |

La comparativa se limita a los tres artefactos citados en la model card, ya que no hay información sobre modelos alternativos de la misma categoría en la documentación disponible.

## Limitaciones y advertencias

- La información técnica disponible es muy escasa: no hay datos de entrenamiento, benchmarks, contexto, idiomas ni capacidades documentadas del modelo base.
- El repositorio tiene 0 descargas y 0 valoraciones, por lo que no existe evidencia pública de uso ni de calidad en producción.
- El formato `.rad` es específico de Radiance; no se documenta compatibilidad con los runtimes de inferencia más habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- El tamaño del contenedor (58,2 GB) exige hardware de gama alta (GPU de 80 GB o reparto entre varias GPU); no es desplegable en GPU de consumo sin cuantización adicional.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible; cualquier uso en producción debería acompañarse de evaluación propia.
- Licencia Apache 2.0 en pesos y drafter, sin restricciones adicionales para uso comercial, pero el conversor no otorga derechos extra sobre los pesos originales.
- El modelo base es un fine-tune de la familia Qwen4 cuyas condiciones de entrenamiento no están documentadas en esta ficha; conviene consultar la model card del modelo original antes de usarlo en producción.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de historial de uso sugieren que se trata de un artefacto reciente y poco validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maxexcloo/qwen4-35b-a3b-unbound-radiance
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
