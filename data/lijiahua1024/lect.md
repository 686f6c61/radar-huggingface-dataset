# LiJiaHua1024/lect

## Resumen

`lect` (v0.4.0, también identificado como `lect_v04`) es un modelo ligero de identificación de idioma (language identification, LID) publicado por LiJiaHua1024 en Hugging Face. No es un modelo generativo: es un clasificador de texto que asigna una etiqueta de idioma y escritura a una cadena de entrada, incluyendo casos de romanización informal (pinyin, romaji, arabizi, transliteraciones cirílicas), homoglifos y mezcla de idiomas. Se distribuye como paquetes binarios `.lect` para la librería Rust `lect`, no como pesos de transformer convencionales.

Su relevancia radica en la relación rendimiento/tamaño: el bundle por defecto ocupa 31,41 MB en disco y el variante `fast` 28,22 MB, con una latencia de decenas de microsegundos en CPU de un solo hilo y sin dependencias de PyTorch ni ONNX. La taxonomía cubre 122 clases: 95 clases nativas de idioma/escritura, 25 romanizaciones informales de teclado, más `zxx_Zxxx` (no-lenguaje: código, SQL, JSON, dominios, matrículas, fechas) y `und_Zyyy`.

La versión v0.4.0 introduce una cascada ortogonal de dos etapas con destilación de conocimiento desde un ensemble profesor de 278M parámetros (0,65 × HashLinear de 1M + 0,35 × xlm-roberta-base), y publica resultados detallados en un benchmark propio, LectBench-Full v0.2, con 69.605 muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos etapas: Stage-1 HashLinear asimétrico `1M × 48` en UINT4 (bloque 16, AVX2+FMA) + Stage-2 ByteCNN dilatado `160ch × 3` con LayerNorm y doble cabeza en FP16 |
| Parametros totales | No disponible (modelo binario; tamaños de bundle de 31,41 MB y 28,22 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada por cadenas cortas; ventana de 160 caracteres en Stage-2) |
| Tipos de cuantizacion | UINT4 (Stage-1) y FP16 (Stage-2); bundles binarios precompilados, no cuantizables por el usuario |
| Idiomas soportados | Multilingüe: 122 clases (95 idiomas/escrituras nativas, 25 romanizaciones informales, `zxx_Zxxx`, `und_Zyyy`) |
| Licencia | Apache-2.0 (campo `license_name`: mit-or-apache-2.0) |
| Formato de pesos | Binario propietario `.lect` (zero-copy), verificado por SHA-256 |

## Arquitectura y entrenamiento

El modelo es una cascada ortogonal de dos etapas. La Stage-1 es un HashLinear asimétrico de `1M × 48` en UINT4 con bloques de 16 y aceleración AVX2+FMA (28,22 MB), que duplica la capacidad de cubos respecto a la versión anterior (512K → 1M) y reduce el peso en 5,0 MB para caber en una caché L3 de 32 MB. Se acompaña de restauración de esqueletos de homoglifos según UTS #39, normalización de caracteres de ancho completo y alfanuméricos matemáticos, eliminación de caracteres de ancho cero y colapso de "antspeak" con doble espacio (99,7 % de precisión en homoglifos). La Stage-2 es una ByteCNN dilatada `[2,4,8]` de `160ch × 3` con LayerNorm y doble cabeza, 3,17 MB en FP16 en disco, destilada con logits suaves Top-8 (T=1,5) desde un ensemble profesor de 278M de parámetros (0,65 × HashLinear 1M + 0,35 × xlm-roberta-base, 93,09 % en dev), entrenada con recorte dinámico en línea de 1–4 límites de palabra consciente de Unicode y EMA de pesos (0,999).

Los datos de entrenamiento (`scale_v5`) suman 8,46M de muestras disjuntas por fuente, extraídas de HPLT 2.0 Cleaned, OPUS-100 y FineWeb-2, enriquecidas con tres rondas de datos curados por LLM: 18.004 filas de vocabulario cotidiano universal de 1–3 palabras en 77 idiomas nativos de escritura compartida, 6.000 filas dirigidas a huecos lingüísticos (ekaviano ASCII `srp_Latn`, dariya magrebí en arabizi, contraste `urd_Latn`/`hin_Latn`) y 2.602 etiquetas de crawl sucias auditadas y purgadas (más 35.725 etiquetas erróneas extremas auto-destiladas durante la destilación). Todo el conjunto se filtró contra un índice de descontaminación congelado de 15,9M de hashes que cubre todas las fuentes de evaluación.

## Capacidades

- Clasificación de idioma y escritura en 122 clases, con separación de variedades cercanas (`zho_Hans`/`zho_Hant`/`yue_Hant`, `srp_Cyrl`/`srp_Latn`, `ind_Latn`/`msa_Latn`, `nob_Latn`/`nno_Latn`).
- Detección de romanizaciones informales de teclado: pinyin espaciado y compacto, romaji, coreano en latín, ruso en latín, arabizi magrebí, transliteraciones del sur de Asia.
- Robustez ortográfica: homoglifos (99,7 %), texto sin diacríticos (97,5 %), leetspeak (97,2 %), antspeak (85,8 %) y variedades "primas" (98,5 %).
- Manejo de préstamos y cambio de código (code-switching), con resultados reportados en LinCE Spa-Eng (97,9 %) y LinCE Hin-Eng (88,7 %).
- Abstención ante ruido: devuelve `zxx_Zxxx` o `und_Zyyy` para código, SQL, CLI, JSON, dominios, correos, matrículas, fechas y galimatías; abstención en fragmentos de código del 97,5 %.
- Salida con etiqueta, indicador booleano `is_romanized` y probabilidad (`res.label`, `res.is_romanized`, `res.prob`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Enrutamiento previo en pipelines multilingües: clasificar cada documento o consulta antes de enviarlo a un modelo o índice específico por idioma, con latencia de 15,4 µs P50 en cadenas cortas y 37,2 MB de RAM neta en CPU de un solo hilo.
- Moderación y filtrado de contenido en tiempo real: descartar o etiquetar entradas no lingüísticas (código, JSON, SQL, matrículas, correos) mediante la clase `zxx_Zxxx` antes de pasarlas a un clasificador de toxicidad o a un LLM.
- Normalización de chats informales: detectar pinyin, romaji o arabizi en mensajes de usuario para aplicar la transliteración o el modelo de comprensión adecuados, con 98,6 % en pinyin espaciado y 97,5 % en pinyin compacto.
- Análisis de corpus web a gran escala: procesar millones de documentos de crawl con bajo coste de memoria (26–37 MB por proceso) y abstención calibrada (ECE de 0,016–0,018) para separar señal de ruido en la fase de limpieza.
- Detección de cambio de código en atención al cliente: identificar tramos en español-inglés o hindi-inglés dentro de una misma conversación para dirigir cada segmento al recurso lingüístico correspondiente.
- Verificación de calidad de datasets de entrenamiento: auditar etiquetas de idioma en corpus existentes y marcar muestras mal etiquetadas, aprovechando el umbral de abstención configurable (98,0 % de recall con 7,3 % de FPR por defecto).
- Filtrado de entradas en formularios y APIs: rechazar o marcar campos con homoglifos o leetspeak sospechosos (99,7 % de precisión en homoglifos, 97,2 % en leetspeak) antes de la validación de negocio.

## Benchmarks y rendimiento

Resultados publicados por el autor en LectBench-Full v0.2 (69.605 muestras):

| Tarea | Metrica | Resultado |
|---|---|---|
| T1 Formal Shared-54 | F1 / Acc | 98,9 % / 98,7 % (All-covered F1: 95,9 %) |
| T2 Web Shared-54 | F1 / Acc | 91,3 % / 92,4 % (+1,0 pp F1 sobre `eldc`) |
| T3 Short Shared-54 | F1 / Acc | 94,7 % / 94,0 % (1–10 chars: 81,0 %; 11–25 chars: 92,4 %; ECE 0,018; `fast` ECE 0,016) |
| T4 Informal Romanization | Macro-F1 / Acc | 61,6 % / 66,3 % (25 clases cubiertas: 88,8 % / 87,4 %) |
| T5 Orthography & Close Varieties | Strict Acc | 92,0 % |
| T6 Loanwords & Code-Switching | All Acc | 92,8 % |
| T7 Noise Abstention | pAUC@10 % / Rec@2 % FPR | 0,968 / 97,1 % (98,0 % recall @ 7,3 % FPR) |
| T8 Caller-Prior Routing | Exactitud / Macro-F1 | 89,0 % / 84,8 % |

Desglose de T4: arabizi de chat 100,0 %, arabizi real 82,7 % (frente a `glotlid_v4` de 745 MB), pinyin espaciado 98,6 %, pinyin compacto 97,5 %, romaji 95,0 %, coreano en latín 94,0 %, ruso en latín 90,0 %. Desglose de T5: homoglifos 99,7 %, sin diacríticos 97,5 %, leetspeak 97,2 %, antspeak 85,8 %, `cousin_joint` 98,5 %. Desglose de T6: LinCE Spa-Eng 97,9 %, LinCE Hin-Eng 88,7 %, `long_matrix` 97,5 %, `short_hard_loanwords` 89,2 %.

Rendimiento en tiempo de ejecución (CPU de un solo hilo, sin PyTorch/ONNX): 37,2 MB de RAM neta, 8,9 ms de carga en frío, 15,4 µs P50 en cadenas cortas (696,8 µs P95) y 39,9 µs P50 en cadenas largas. El bundle `fast` reduce a 26,0 MB de RAM, 12,2 µs en cadenas cortas y 31,3 µs en largas.

El autor menciona además una verificación ciega con terceros sobre 463.864 muestras, pero el texto disponible está truncado y no permite reproducir los resultados completos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con 26,0 MB (variante `fast`) o 37,2 MB (variante `default`) de RAM neta.
- GPU recomendadas: no disponibles ni necesarias; el diseño está optimizado para CPU con AVX2+FMA.
- Cabe en cualquier equipo consumer: incluso en Raspberry Pi o contenedores con límites de memoria bajos, dado el consumo inferior a 40 MB.
- Opciones de despliegue: librería Rust `lect` (instalación vía `pip install lect`); descarga y verificación SHA-256 automáticas de `lect_v04.lect` en `~/.cache/lect/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos transformer.
- Latencia y throughput: 15,4 µs P50 en cadenas cortas y 39,9 µs P50 en cadenas largas (variante `default`); 12,2 µs y 31,3 µs respectivamente con `fast`. Carga en frío de 8,9 ms.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | Licencia | Notas |
|---|---|---|---|---|
| `lect` v0.4.0 (default) | 31,41 MB | Cascada HashLinear UINT4 + ByteCNN FP16 | Apache-2.0 | 122 clases; abstención calibrada; 15,4 µs P50 en CPU |
| `lect` v0.4.0 (`fast`) | 28,22 MB | Solo Stage-1 HashLinear UINT4 | Apache-2.0 | 26,0 MB RAM; 12,2 µs P50; supera a `lingua-high` (1,37 GB) según el autor |
| `lingua` (high) | 1,37 GB | Clasificador estadístico de n-gramas | Apache-2.0 | Referencia en LID de alta precisión; mucho mayor en disco y RAM |
| `glotlid_v4` | 745 MB | Modelo de identificación de idioma de Meta | No disponible en la información | Comparable en arabizi real: 82,7 % de `lect` frente al resultado de `glotlid_v4` |
| `eldc` | No disponible | Clasificador de idioma web | No disponible en la información | `lect` lo supera en +1,0 pp F1 en T2 Web Shared-54 |

Los datos de `lingua`, `glotlid_v4` y `eldc` provienen únicamente de las afirmaciones comparativas de la model card; no se dispone de especificaciones verificadas independientemente en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador de etiquetas, no un generador: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- En cadenas muy cortas (1–10 caracteres) la precisión cae al 81,0 %, por lo que entradas mínimas como nombres de usuario o palabras sueltas son propensas a error.
- La romanización informal sin clase cubierta cae a 61,6 % Macro-F1 (66,3 % de exactitud); el rendimiento alto (88,8 %) solo aplica a las 25 clases cubiertas.
- El rendimiento en "antspeak" (85,8 %) y en préstamos cortos difíciles (89,2 %) es notablemente inferior al de texto formal.
- La abstención por defecto opera con 7,3 % de falsos positivos, lo que puede descartar contenido válido en dominios ruidosos; conviene ajustar el umbral según el caso de uso.
- La lista de idiomas no está publicada en detalle en la información disponible; solo se citan ejemplos concretos de clases.
- La licencia figura como Apache-2.0 en los metadatos, pero el campo `license_name` indica `mit-or-apache-2.0`; conviene verificar el archivo LICENSE del repositorio antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la verificación ciega con terceros aparece truncada en la model card; la validación independiente es limitada.
- Los bundles son binarios propietarios `.lect` acoplados a la librería Rust `lect`; no son portables a otros runtimes sin reimplementar el formato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiJiaHua1024/lect
- Librería `lect` en GitHub: https://github.com/LiJiaHua1024/lect
- Benchmark LectBench-Full v0.2: no disponible como enlace en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
