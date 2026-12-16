# finnuen/TranslateServer-models

## Resumen

`finnuen/TranslateServer-models` no es un modelo entrenado por su autor, sino un repositorio espejo que agrupa cuatro archivos GGUF cuantizados en Q4_K_M utilizados por el catálogo de modelos del proyecto Translate Server. Los archivos son copias sin modificar de repositorios upstream, almacenadas para garantizar la disponibilidad de las descargas si los repositorios originales se mueven o se eliminan.

El repositorio contiene un modelo de traducción especializado en manga japonés (`manga-v5-Q4_K_M.gguf`, procedente de Hy-MT2-1.8B-JP-Manga-Finetune-v5) y tres variantes de PLaMo 3 Translate de Preferred Networks en tamaños de 0,8B, 2B y 8B parámetros. La suma de los pesos en metadatos del Hub es de 1.791.080.448 parámetros, y el tamaño total del repositorio es de 8,8 GB.

Su relevancia es práctica: ofrece un punto de descarga estable y verificado por SHA-256 para modelos de traducción ligeros que pueden ejecutarse en local con llama.cpp u otros runtimes compatibles con GGUF, orientados a tareas de traducción y localización, en particular del japonés al inglés o a otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los archivos son GGUF derivados de modelos transformer; la arquitectura concreta de cada upstream no se detalla en la información disponible) |
| Parametros totales | 1.791.080.448 (suma de pesos en metadatos del Hub); por archivo: 0,8B, 1,8B, 2B y 8B según el nombre del fichero |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización incluida) |
| Idiomas soportados | no disponibles (los modelos upstream están orientados a traducción, con foco en japonés) |
| Licencia | Mixta: `manga-v5` bajo Apache-2.0; `plamo-3-translate-*` bajo PLaMo Community License (gratuita para uso personal y no comercial; uso comercial requiere registro o acuerdo separado) |
| Formato de pesos | GGUF |

Detalle de los archivos incluidos:

| Archivo | Tamano (bytes) | SHA-256 |
|---|---:|---|
| `manga-v5-Q4_K_M.gguf` | 1.133.080.512 | `e4ed3cf8535c4e99e4b9f3d930ecc6f93bc3b3e0b4b5edca872c4cff5a112abe` |
| `plamo-3-translate-0.8b-Q4_K_M.gguf` | 573.126.848 | `70891ec70dc7ab4205745a38307867c2881b99239f20327927633abfe4bc9ec6` |
| `plamo-3-translate-2b-Q4_K_M.gguf` | 1.807.203.040 | `1ffd9073afcc70e35ccc942428aa2b73d7aa2b9ea779bf504b775369e0276c13` |
| `plamo-3-translate-8b-Q4_K_M.gguf` | 5.280.445.728 | `94e5d3f91b421f7c8900ddaac27b11a19f7441426c954bbb25a2fd60a1640187` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento de los modelos subyacentes. Lo que se sabe es que los cuatro ficheros son cuantizaciones GGUF en formato Q4_K_M de modelos transformer orientados a traducción: Hy-MT2 1.8B con un fine-tuning específico para manga japonés (v5) y la familia PLaMo 3 Translate de Preferred Networks en versiones de 0,8B, 2B y 8B.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye en la carpeta `upstream/` las model cards originales y la plantilla de chat, que son la fuente autorizada para consultar estos detalles.

## Capacidades

- Traducción de texto, con especialización declarada en traducción de manga japonés en el caso de `manga-v5`.
- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Ejecución local mediante runtimes GGUF (llama.cpp y derivados).
- Capacidades multilingües: no disponibles en detalle; los modelos upstream están orientados a traducción, presumiblemente con japonés como idioma fuente principal.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Traducción de manga y cómics japoneses: `manga-v5-Q4_K_M.gguf` está específicamente ajustado para texto de manga, por lo que puede integrarse en pipelines de localización que procesen diálogos y textos de viñetas de forma local y sin coste por token.
- Servidor de traducción autoalojado: el proyecto Translate Server usa estos cuatro ficheros como catálogo, de modo que un despliegue propio puede ofrecer traducción en varios tamaños según los recursos disponibles.
- Traducción en dispositivos con recursos limitados: la variante de 0,8B en Q4_K_M ocupa unos 573 MB, lo que permite ejecutarla en portátiles sin GPU dedicada o en entornos con poca memoria.
- Traducción de mayor calidad en servidor: la variante de 8B en Q4_K_M (unos 5,3 GB) es adecuada para despliegues en GPU con 8 GB o más de VRAM cuando se prioriza calidad sobre latencia.
- Procesamiento por lotes de documentos: los modelos GGUF pueden ejecutarse con llama.cpp en modo batch para traducir grandes volúmenes de texto sin depender de API externas.
- Integración en aplicaciones de escritorio o extensiones: al ser GGUF y estar disponibles con checksums verificados, es sencillo empaquetarlos en aplicaciones que necesiten traducción offline reproducible.
- Evaluación comparativa de modelos de traducción: disponer de tres tamaños de PLaMo 3 Translate y un modelo especializado en manga en el mismo repositorio facilita pruebas A/B de calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (Q4_K_M, aproximadamente 4,5-5 bits por peso más overhead de contexto):
  - `plamo-3-translate-0.8b`: alrededor de 0,6-1 GB de VRAM; ejecutable en CPU.
  - `manga-v5` (1,8B): alrededor de 1,2-1,8 GB de VRAM; ejecutable en CPU con latencia moderada.
  - `plamo-3-translate-2b`: alrededor de 1,8-2,5 GB de VRAM.
  - `plamo-3-translate-8b`: alrededor de 5,5-6,5 GB de VRAM.
- GPU recomendadas: las variantes pequeñas funcionan en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4060); la de 8B se beneficia de RTX 3070/4070 o superiores con 8 GB o más de VRAM; en entornos de servidor, A100, H100 o L40S ofrecen margen sobrado.
- Cabe en GPU consumer: sí, las cuatro variantes en Q4_K_M caben en GPUs consumer de gama media; la de 8B requiere al menos 8 GB de VRAM para un contexto razonable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama-cpp-python o bindings equivalentes); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que convertir los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT2 1.8B Manga v5 (incluido como `manga-v5`) | 1,8B | no disponible | Traducción de manga JP | Apache-2.0 | GGUF en este repo y en el upstream |
| PLaMo 3 Translate 0.8B / 2B / 8B (incluidos) | 0,8B / 2B / 8B | no disponible | Traducción general | PLaMo Community License | GGUF en este repo y en pfnet/* |
| Otros modelos de traducción GGUF de tamano similar | no disponible | no disponible | Traducción | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo: no hay garantía de soporte, actualizaciones ni corrección de errores por parte del autor del repositorio; los derechos pertenecen a los autores originales.
- La licencia es mixta: `manga-v5` es Apache-2.0, pero las variantes PLaMo 3 Translate usan la PLaMo Community License, que restringe el uso comercial sin registro o acuerdo separado. Verificar antes de desplegar en producción.
- Solo se ofrece cuantización Q4_K_M; no hay versiones en Q8, FP16 ni otras cuantizaciones en este repositorio, lo que limita el ajuste fino de calidad frente a memoria.
- No hay información sobre longitud de contexto, idiomas soportados ni benchmarks; no es posible estimar calidad de traducción sin evaluar los modelos upstream.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; en tareas de traducción conviene validar la salida en dominios sensibles.
- Los modelos están orientados a traducción; no deben asumirse capacidades generales de razonamiento, código o agentes.
- El repositorio se creó y actualizó en 2026 según los metadatos del Hub; conviene comprobar que los commits upstream referenciados siguen siendo accesibles para auditoría.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finnuen/TranslateServer-models
- Proyecto Translate Server: https://github.com/finnuen/TranslateServer
- Upstream `manga-v5`: https://huggingface.co/fumetodev/Hy-MT2-1.8B-JP-Manga-Finetune-v5-GGUF/tree/1cddec54d7770159ccbfa83498cf5e876fe3d4db
- Upstream `plamo-3-translate-0.8b`: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF/tree/437115d67f543bcf630eac1cdc0735f8cdee4b2e
- Upstream `plamo-3-translate-2b`: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF/tree/784723518cc5a92bdca184a79b4b9934c9543b2d
- Upstream `plamo-3-translate-8b`: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF/tree/ac627e5679d01c716bddea731fa310a1b57f1d43
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
