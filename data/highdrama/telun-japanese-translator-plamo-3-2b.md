# highdrama/Telun-Japanese-Translator-PLaMo-3-2B

## Resumen

Telun-Japanese-Translator-PLaMo-3-2B es un ajuste fino (LoRA) del modelo de traduccion japones `pfnet/plamo-3-translate-2b` de Preferred Networks, creado por el usuario highdrama para traducir en ambos sentidos entre japones y telun, una lengua construida (conlang) disenada para un juego de fantasia. No es un modelo oficial de Preferred Networks, sino un derivado no afiliado ni respaldado por la empresa, distribuido bajo la licencia comunitaria de PLaMo.

El modelo resuelve un problema muy especifico: la traduccion bidireccional japones-telun, incluyendo matices gramaticales del telun imposibles de cubrir con un traductor generico, como la evidencialidad del verbo (si el hablante lo vio, lo oyo o lo infirio), que se codifica en la vocal del verbo. Con aproximadamente 2,87 mil millones de parametros, se ofrece en dos formatos: un delta LoRA en safetensors que debe aplicarse sobre el modelo base, y un GGUF cuantizado en 8 bits (Q8_0) de unos 3,1 GB para ejecucion directa con llama.cpp.

Es relevante para desarrolladores de videojuegos, creadores de mundos y experimentadores en lenguas artificiales o modelos de traduccion de bajo tamano, ya que demuestra el ajuste fino de un modelo de 2B con muy pocos recursos y proporciona un conjunto completo de herramientas (diccionario, fuentes tipograficas CC0 y scripts de uso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: PLaMo 3 Translate 2B, fine-tune LoRA) |
| Parametros totales | 2.878.595.584 (~2,88 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); ademas, delta LoRA en safetensors |
| Idiomas soportados | japones (ja) y telun (lengua construida) |
| Licencia | plamo-community-license |
| Formato de pesos | safetensors (delta LoRA) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `pfnet/plamo-3-translate-2b`, un transformer de 2B orientado a traduccion desarrollado por Preferred Networks. Sobre esa base se aplico un ajuste fino mediante LoRA: el repositorio incluye un diferencial (`telun-2b-lora.safetensors`) con las matrices LoRA y dos embeddings que indican la direccion de traduccion (japones a telun o telun a japones), sin incluir los pesos originales. La configuracion del diferencial (modelo base, rango `r`, `alpha`) se encuentra en `telun-2b-lora.json` y en la cabecera del safetensors.

El proceso de traduccion no funciona con llamadas directas al modelo: el pipeline incluye una fase de pre y postprocesado (normalizacion de expresiones, ajuste de ortografia de nombres propios, segmentacion del telun caracter a caracter con separador `|` entre palabras). El telun tiene verbos iniciales de frase y flexion vocalica de evidencialidad (por ejemplo, `salan` = visto, `selen` = oido, `solon` = inferido), y el modelo aprende a reproducir estas marcas. La evaluacion del autor, realizada sobre 3.695 frases ida y vuelta con un LLM juez, reporta un 7,7 % de errores claros en la variante de 2B (frente al 12,0 % de la de 0,8B). No se publican detalles de volumen de datos, composicion del corpus ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Traduccion bidireccional japones-telun, incluyendo frases complejas y nombre propios en katakana.
- Generacion de texto con modo conversacional (etiqueta `conversational` en los metadatos).
- Reproduccion de marcas gramaticales del telun: orden verbo-inicial, evidencialidad vocalica y flexion verbal.
- Salida segmentada del telun por caracteres y palabras, apta para su procesado posterior.
- Opcion de estilo de cortesia en japones (`tone="polite"`, que ajusta el final de frase a `desu/masu`).
- DoS direccionales integrados en el delta: el sistema recibe `tl2ja` en el mensaje `system` para la vuelta telun-japones.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y servidores llama.cpp (`llama-server`).
- No soporta tool calling, agentes multi-paso, vision, audio ni razonamiento general declarados.

## Casos de uso

- Integracion en videojuegos de fantasia: para generar dialogos de PNJ en telun y mostrar su traduccion al jugador; el modelo cabe en una GPU de consumo y el GGUF Q8_0 de 3,1 GB permite empaquetarlo con el juego.
- Herramientas de escritura de mundo: para redactar inscripciones, nombres de lugares o textos rituales en telun a partir de borradores en japones, aprovechando la coherencia gramatical del idioma artificial.
- Traduccion de documentacion del conlang: para convertir material didactico o entradas de diccionario japones a telun y comprobar su reversibilidad mediante la ida y vuelta.
- Analisis linguistico asistido: para producir corpus paralelos japones-telun que sirvan a investigadores de lenguas artificiales para estudiar fenomenos como la evidencialidad.
- Localizacion de interfaces y prologos narrativos: el ajuste por LoRA sobre un modelo de traduccion permite adaptar el registro de forma local sin reentrenar desde cero.
- Pruebas de bajo recurso: para experimentar con fine-tune LoRA de un modelo de 2B en una tarea muy especializada, usando el delta de 296 MB en lugar de los pesos completos.
- Generacion de subtitulos o letras en telun para videos y musica, apoyada por las tres fuentes tipograficas CC0 incluidas para representar la escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es una evaluacion interna del autor:

| Metrica | Valor |
|---|---|
| Frases evaluadas (ida y vuelta) | 3.695 |
| Tasa de errores claros (juez LLM) | 7,7 % (2B) frente a 12,0 % (0,8B) |
| Fallos en causativa-pasiva | ~1 de cada 4 frases en el modelo de 2B |

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa unos 3,1 GB en disco y requiere aproximadamente 3,5-4 GB de VRAM en ejecucion con `-ngl 99`; el delta LoRA sobre el modelo base en bfloat16 necesita alrededor de 6 GB.
- GPU recomendadas: funciona en RTX 3060 12 GB, RTX 4070 o superiores; en entornos de servidor, cualquier A100, H100, L4 o L40S con al menos 8 GB.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM usando el GGUF Q8_0; tambien puede ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: `llama-server` de llama.cpp (version b13494 verificada), `--jinja --no-prefill-assistant`; en el camino PyTorch, transformers y safetensors para aplicar el LoRA sobre `pfnet/plamo-3-translate-2b`.
- Latencia y throughput estimados: no disponibles (no se reportan mediciones de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Telun-Japanese-Translator-PLaMo-3-2B | ~2,88 B | No disponible | ja, telun | plamo-community-license | 7,7 % de errores claros en 3.695 frases |
| Telun-Japanese-Translator-PLaMo-3-0.8B | ~0,8 B | No disponible | ja, telun | plamo-community-license | 12,0 % de errores claros |
| pfnet/plamo-3-translate-2b (modelo base) | 2 B | No disponible | japones y otros (no detallados) | plamo-community-license | No disponible para telun |

No se conocen otros modelos publicos de traduccion japones-telun, por lo que la comparativa se limita a la variante 0,8B del mismo autor y al modelo base.

## Limitaciones y advertencias

- Modelo no oficial: no esta afiliado ni respaldado por Preferred Networks; es un derivado de la comunidad.
- Sin uso directo: la llamada al modelo sin pasar por las herramientas de `telun` da resultados pobres, ya que se requieren pre y postprocesado (segmentacion, ortografia de nombres, marcador de direccion `tl2ja`).
- Debilidad conocida en causativa-pasiva: aproximadamente una de cada cuatro frases con este patron se traduce mal en el modelo de 2B.
- Errores de correferencia y de registro: la documentacion muestra casos en los que el origen de la informacion cambia al traducir y en los que se pierde el matiz de causativa.
- Tabla de evaluacion limitada: la tasa de errores es autoinformada y usa un juez LLM "laxo", por lo que puede ser optimista o no reproducible.
- Riesgo de alucinacion en nombres propios y terminos fuera del dominio del conlang.
- Cobertura linguistica restringida a japones y telun; no se garantiza el comportamiento en otros idiomas.
- Licencia comunitaria PLaMo: conviene revisar las restricciones de uso comercial y redistribucion antes de integrarla en productos.
- Las fuentes tipograficas y el diccionario se licencian bajo CC0 de forma independiente al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/highdrama/Telun-Japanese-Translator-PLaMo-3-2B
- Pagina explicativa del conlang telun: https://telun.highdrama.net
- Diccionario y herramientas (dataset): https://huggingface.co/datasets/highdrama/telun
- Variante 0.8B: https://huggingface.co/highdrama/Telun-Japanese-Translator-PLaMo-3-0.8B
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-ja
