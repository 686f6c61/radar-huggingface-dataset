# kataguru/Agent-Venus-125BA6B-QuantWise-v4.1-GGUF

## Resumen

Kataguru Agent-Venus-125BA6B QuantWise v4.1 es una cuantización en formato GGUF del modelo multimodal `inclusionAI/Agent-Venus-125BA6B`, publicada por el usuario kataguru. Se trata de una variante orientada a despliegue local en `llama.cpp` que combina cuantización GPTQ por capas con corrección Ridge en los expertos MoE y una eliminación de sesgo de signo. Según la model card, no se aplicó poda de expertos (0 % de poda) y el modelo deriva directamente de los pesos BF16 originales.

El modelo base es una arquitectura MoE multimodal (image-text-to-text) con aproximadamente 125.000 millones de parámetros, de los cuales 51.200.245.760 se almacenan en los metadatos del repositorio. El repositorio incluye archivos GGUF divididos en dos partes, tablas Engram/Per-Layer Embedding (`--ple`) y un proyector de visión (`--mmproj`) opcional.

La relevancia actual reside en que ofrece varias precisiones para ejecutar un modelo de este tamaño en hardware de consumo o semiprofesional (48–96 GB de VRAM), manteniendo comportamiento de razonamiento, código y capacidad multilingüe, además de una modificación denominada SOMA-LAST que elimina rechazos innecesarios en las capas residuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), base `inclusionAI/Agent-Venus-125BA6B` |
| Parametros totales | ~125.000 millones (nombre del modelo); 51.200.245.760 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (la configuración de ejemplo usa `-c 32768`) |
| Tipos de cuantizacion | GGUF QuantWise 4.1 en dos niveles: Good y Medium; Engram IQ4_NL y Q5_1; mmproj Q8_0 y F16 |
| Idiomas soportados | no disponible (la model card menciona verificaciones en finés, inglés y código) |
| Licencia | `other` / qwen-community-1.0 |
| Formato de pesos | GGUF (dividido en dos archivos por límite de 50 GB del Hub) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE multimodal con capacidades de visión y enrutado de expertos. La cuantización QuantWise 4.1 aplica cuatro mecanismos matemáticos según la model card: GPTQ secuencial por capas con descomposición de Cholesky sobre tensores densos (192/192 matrices densas) y expertos MoE `gate`/`up`; regresión Ridge SwiGLU unificada sobre los expertos `down` de MoE bajo la geometría de activaciones reales; eliminación de sesgo de signo (corrección asociada a `llama.cpp#35179`) horneada en los pesos; y SOMA-LAST, una eliminación quirúrgica de censura aplicada en las capas L12–L40 sobre proyecciones residuales (58 tensores residuales modificados, 0 expertos MoE afectados).

La calibración de la cuantización utilizó 96 documentos multilingües y de código de 512 tokens. La validación hold-out reportada muestra un MSE de 0,0290 a 0,0201 (−30,7 %) en la variante Good y de 0,1466 a 0,0981 (−33,1 %) en la variante Medium respecto a RTN. No se detalla en la información disponible el número de tokens de entrenamiento original, la composición del dataset ni si el modelo base se sometió a RLHF o DPO.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con soporte de visión mediante proyector `mmproj`.
- Razonamiento y generación de código, con verificaciones reportadas en Python.
- Comprensión de imágenes y OCR; la model card reporta una verificación de OCR exacto en 198 ms.
- Capacidades multilingües verificadas en finés e inglés.
- Comportamiento de chat con configuración recomendada de muestreo (`temp=0.6`, `top_p=0.95`, `top_k=20`), ajustada a `temp=0.2` para texto y `temp=0.0` para OCR en las pruebas.
- Capacidad denominada "uncensored" en las etiquetas, aplicada mediante la modificación SOMA-LAST sobre proyecciones residuales, lo que según la model card preserva el razonamiento, el código y la precisión multilingüe.
- No se menciona en la información proporcionada soporte explícito de tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Despliegue local de asistente multimodal: con las variantes Medium (47,44 GiB) o Good (61,47 GiB), el modelo puede ejecutarse en estaciones de trabajo con 48–96 GB de VRAM y atender entradas de imagen y texto mediante `llama-server`, útil para entornos con requisitos de privacidad de datos.
- Procesamiento de OCR y extracción de texto de documentos: la model card reporta OCR exacto con `temp=0.0` y proyector `mmproj` Q8_0, aplicable a digitalización y extracción estructurada de información de imágenes.
- Generación de código en pipelines locales: la verificación reportada en Python con `Medium` alcanza 22,58 tok/s, adecuado para asistentes de código integrados en entornos de desarrollo con hardware de consumo.
- Atención y generación multilingüe en finés e inglés: las pruebas verificadas en prosa finesa (22,55 tok/s con Medium, 13,29 tok/s con Good) indican uso viable en aplicaciones de texto en esos idiomas.
- Investigación y evaluación de cuantizaciones GPTQ en MoE: el lanzamiento documenta métricas de MSE y número de tensores modificados, útil como referencia reproducible para comparar técnicas de cuantización.
- Asistentes de chat sin restricciones innecesarias: la modificación SOMA-LAST reduce rechazos en conversaciones factuales (la model card menciona "zero-refusal factual history") para dominios donde los filtros genéricos son problemáticos.
- Experimentación con modelos de gran tamaño en hardware de 48 GB: la variante Medium se ejecutó en 2× RTX 5090 / 3× Blackwell a 22,6 tok/s según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de cuantización y velocidades de inferencia, que se resumen a continuación:

| Metrica | Good | Medium |
|---|---|---|
| Tamano total de pesos | 61,47 GiB (33,5 + 28,0 GiB) | 47,44 GiB (27,8 + 19,7 GiB) |
| MSE hold-out vs RTN | 0,0290 -> 0,0201 (−30,7 %) | 0,1466 -> 0,0981 (−33,1 %) |
| Tensores densos mejorados | 192/192 | 192/192 |
| Throughput verificado | 13,29 tok/s (`-ngl 28`) | 22,55-22,58 tok/s |
| Verificación OCR | no disponible | 198 ms |

## Requisitos de hardware

- VRAM estimada: Good requiere 64–96 GB de VRAM, o 48 GB de VRAM con descarga a RAM (`-ngl 28`). Medium requiere 48 GB de VRAM.
- GPU recomendadas: Blackwell (la model card menciona 3× Blackwell y 2× RTX 5090), configuración verificada con RTX 5070 Ti + 2× RTX 5060 Ti (48 GB totales).
- GPU de consumo: cabe en configuraciones de dos o tres GPUs de consumo (RTX 5090, RTX 5070 Ti, RTX 5060 Ti); no se indica que quepa en una única GPU de consumo.
- Opciones de despliegue: `llama.cpp` (versión b13029 usada en las pruebas), `llama-server`, LM Studio; carga automática de archivos divididos indicando `...-00001-of-00002.gguf`.
- Archivos auxiliares: Engram `IQ4_NL` (26,82 GiB) o `Q5_1` (35,76 GiB) mediante `--ple`; proyector de visión `mmproj` Q8_0 (585 MiB) o F16 (863 MiB).
- Throughput y latencia reportados: 22,6 tok/s con Medium en 2× RTX 5090 / 3× Blackwell; 13,29 tok/s con Good; OCR en 198 ms.

## Comparativa con modelos similares

En la información proporcionada solo se describe el modelo base `inclusionAI/Agent-Venus-125BA6B` en BF16, sin otras alternativas comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru Agent-Venus-125BA6B QuantWise v4.1 (GGUF) | ~125B (51,2B en metadatos) | no disponible | 22,6 tok/s (Medium, 48 GB) | qwen-community-1.0 | Hugging Face, 185,7 GB repo |
| inclusionAI/Agent-Venus-125BA6B (BF16 base) | ~125B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información disponible no incluye detalles sobre sesgos conocidos ni evaluación de alucinación.
- La licencia `qwen-community-1.0` condiciona el uso comercial; conviene revisar sus términos antes de producción.
- La modificación SOMA-LAST altera 58 tensores residuales para reducir rechazos; puede comportar cambios de comportamiento no evaluados exhaustivamente fuera de las pruebas reportadas.
- No se especifican los idiomas soportados oficialmente; las verificaciones se limitan a finés, inglés y código.
- La longitud de contexto del modelo base no se documenta; la configuración de ejemplo usa 32768 tokens.
- El tamaño completo de pesos (más archivos Engram y proyector) exige VRAM considerable: sin Engram y mmproj el despliegue no reproduce las verificaciones reportadas.
- La cuantización a 4–5 bits introduce degradación; el MSE reportado es respecto a RTN, no frente a BF16 original, por lo que no cuantifica la pérdida total.
- Las velocidades reportadas dependen de hardware y versión de `llama.cpp` (b13029) concretos; no garantizan rendimiento en otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Agent-Venus-125BA6B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- DOI QuantWise 4.1: https://zenodo.org/record/25700661
- Issue de referencia de llama.cpp: `llama.cpp#35179` (mencionado en la model card, sin URL completa en la información proporcionada)
