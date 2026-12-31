# jmtl/hk-cantonese-cc0-qwen3-tts

## Resumen
`hk-cantonese-cc0-qwen3-tts` es un adaptador LoRA (formato PEFT) desarrollado por el usuario jmtl que dota al modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` de una voz femenina en cantonés de Hong Kong. El adaptador se publica bajo licencia Apache 2.0, ocupa 0,3 GB en el repositorio y se integra mediante librería `peft`. La última versión disponible es la v0.0.6 (25-12-2026), que añadió una fila de idioma `cmn` para leer también mandarín, manteniendo sin cambios el resto de pesos respecto a la v0.0.5.

El problema que resuelve es la falta de voces cantonesas naturales y de calidad en los modelos TTS abiertos: el cantonés de Hong Kong (`yue`) tiene pocos recursos públicos y apenas está cubierto por voces sintéticas de calidad. Este adaptador permite generar habla con acento cantonés usando un pipeline de 1,7B parámetros que puede ejecutarse tanto en Python (PEFT) como en un binario precompilado `ggtts` sin necesidad de Python ni de GPU NVIDIA, consumiendo solo CPU.

Es relevante ahora porque el modelo se distribuye también en formato GGUF (8-bit y 4-bit) con un ejecutable de código abierto (`ggtts`) y aplicaciones lectoras para Android y Windows, lo que rebaja enormemente la barrera de uso para audiolibros, lectura de EPUB y accesibilidad en dispositivos sin GPU. La información disponible indica además pruebas automáticas con reconocedores de voz en diez idiomas, si bien solo existe validación humana para cantonés, mandarín e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo TTS base Qwen3-TTS 12Hz; el backbone no se detalla en la información disponible |
| Parametros totales | 1,7B (modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base`); los parámetros del adaptador no se detallan |
| Parametros activos | No aplica (adaptador LoRA, no MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | GGUF 8-bit y 4-bit; pesos PEFT en safetensors |
| Idiomas soportados | Cantonés (`zh`/`chinese`), mandarín (`cmn`), inglés, coreano, alemán, francés, ruso, español, japonés, portugués, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); GGUF (versión cuantizada) |

Otros datos: repositorio de 0,3 GB, pipeline `text-to-speech`, creado el 2026-09-07, actualizado el 2026-12-31, 594 descargas y 3 likes en el momento de la consulta.

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA entrenado sobre la base `Qwen3-TTS-12Hz-1.7B` (la referencia "12Hz" corresponde al tokenizador/rate del modelo TTS de Qwen, según se desprende del nombre). El adaptador se distribuye con la librería `peft` y se combina con el backbone para sintetizar voz femenina en cantonés de Hong Kong. A partir de la v0.0.6 se añadió una fila de idioma `cmn` (mandarín) sin modificar el resto de pesos: es decir, la v0.0.6 solo introduce ese nuevo idioma y el resto de la arquitectura es idéntica a la v0.0.5.

El entrenamiento, según la model card, se realizó sobre el dataset `JackyHoCL/common_voice_22_yue` (Common Voice 22 en cantonés). La model card indica que los detalles completos de las pruebas y del entrenamiento están en `docs/MODEL_CARD.md` dentro del paquete; el número exacto de tokens, la composición del dataset y si se aplicó RLHF/DPO no están detallados en la información disponible. El proceso de verificación descrito por el autor incluye pruebas automáticas de reconocimiento de voz en diez idiomas (comparando el modelo adaptado frente al base mediante error de palabra o de carácter con un margen de 0,05) y una evaluación humana a ciegas en cantonés (15 párrafos a favor de la v0.0.5 frente a 8 de la v0.0.1, y 16 iguales). No consta ningún mecanismo tipo decodificación especulativa ni atención lineal descrito.

## Capacidades
- Síntesis de voz (TTS) en cantonés de Hong Kong con voz femenina (`chinese`/`zh` es cantonés; no existen etiquetas `cantonese` ni `yue`).
- Síntesis de voz en mandarín a partir de la v0.0.6 solicitando `cmn` o `mandarin`.
- Síntesis multilingüe (lista oficial de 11 lenguajes): inglés, coreano, alemán, francés, ruso, español, japonés, portugués e italiano, además de cantonés y mandarín.
- Ejecución en CPU sin NVIDIA mediante el binario `ggtts` y los GGUF; dos núcleos tardan unos 30 segundos por frase corta según la model card.
- Uso desde Python a través de `peft` (adaptador safetensors) o desde `qwen3-tts.cpp` para los GGUF.
- Integración en aplicaciones de lectura: la release de `ggtts` incluye lectores que pronuncian EPUB en Android y Windows.
- No dispone de tool calling, razonamiento multietapa ni visión: es un modelo TTS puro.

## Casos de uso
- Audiolibros y lectura de EPUB en cantonés: usar `ggtts` (versión CPU) o `qwen3-tts.cpp` con el GGUF para narrar capítulos divididos en fragmentos de 35-40 caracteres (cantonés) o 40 caracteres (mandarín) a fin de evitar cortes a mitad de frase.
- Asistentes de voz en apps de Android: integrar la release de `ggtts` para Android y emitir respuestas habladas en cantonés, aprovechando que el modelo se distribuye como binario sin Python ni GPU NVIDIA.
- Contenido para accesibilidad: convertir noticias o páginas web en audio en cantonés para usuarios que prefieran consumo auditivo, con la ventaja de licencia Apache 2.0 y de que puede desplegarse localmente sin conexión a un servicio en la nube.
- Dooblaje de vídeos cortos en cantonés: generar locuciones de 10 segundos o menos por clip con la voz `hk_voice_343` y montar el audio en un pipeline de edición; la comprobación humana de la v0.0.5 indica que la calidad percibida mejoró significativamente respecto a la v0.0.1.
- Generación de prompts de voz para datos sintéticos: producir corpus hablado en cantonés o mandarín para entrenar o evaluar reconocedores de voz, teniendo en cuenta las limitaciones de longitud máxima mencionadas en la model card.
- Atención al cliente telefónica o por audio en centros de Hong Kong: sintetizar respuestas cortas y repetitivas en cantonés de forma local y económica, dado que el modelo cabe en CPU con 1,59 GB de descarga la primera vez que se ejecuta.
- Pruebas de producto multilingüe: validar la voz `hk_voice_343` en inglés, español u otros idiomas listados para audios de introducción o avisos, aunque la model card advierte que la naturalidad de esos idiomas no está verificada por hablantes nativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card sí recoge evaluaciones cualitativas y de reconocimiento de voz, que se resumen a continuación sin convertirlas en métricas formales:

| Evaluación | Resultado descrito |
|---|---|
| Cantonés (evaluación humana a ciegas, v0.0.5 vs v0.0.1) | v0.0.5 preferida en 15 párrafos, v0.0.1 en 8, empate en 16 |
| Diez idiomas no cantoneses (ASR automático, 528 clips) | 13 clips del GGUF 8-bit y 27 del GGUF 4-bit perdieron al menos la última palabra/carácter; el modelo base no perdió ninguna |
| Perdidas de dos palabras o más | 4 clips con 8-bit y 19 con 4-bit (equivalente a 4 caracteres en mandarín, japonés y coreano) |
| GGUF 4-bit en japonés, portugués e italiano | No superó la prueba; solo se recomienda el 8-bit |

## Requisitos de hardware
- VRAM: no disponible de forma explícita; el modelo base tiene 1,7B parámetros, por lo que una cuantización de 8 bits del GGUF descarga 1,59 GB en el primer arranque y los pesos del adaptador ocupan 0,3 GB en el repositorio.
- GPU recomendadas: no disponible. La model card destaca que se puede usar sin GPU NVIDIA; la vía rá pida recomendada es CPU x86-64 con glibc 2.35 o superior (Ubuntu 22.04 o equivalente) y `libgomp`.
- Cabe en GPU de consumo: no disponible; el fabricante no da recomendaciones de GPU. Si se usa el backbone completo en GPU, los requisitos no están documentados en la información aportada.
- Opciones de despliegue: `ggtts` (binario precompilado con GGUF), `qwen3-tts.cpp` (con `-l` para idioma), y Python con `peft` (adaptador sobre `Qwen/Qwen3-TTS-12Hz-1.7B-Base`).
- Latencia y throughput: con dos núcleos de CPU, aproximadamente 30 segundos por frase corta en `ggtts` v1.1.6 sobre Linux x86-64. No se han publicado cifras de throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jmtl/hk-cantonese-cc0-qwen3-tts` | LoRA TTS sobre Qwen3-TTS 12Hz | 1,7B (base) | 11 lenguajes, foco cantonés de Hong Kong | Apache 2.0 | Hugging Face + GGUF + binario `ggtts` |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | TTS base | 1,7B | Multilingüe (el listado exacto del base no se detalla) | No disponible en la información | Hugging Face |
| `jmtl/hk-cantonese-cc0-qwen3-tts-GGUF` | Versión cuantizada del anterior | 1,7B | Igual que el adaptador | Apache 2.0 | GGUF 8-bit y 4-bit |

No se dispone en la búsqueda de otras alternativas comparables de TTS cantónés de código abierto con parámetros, contexto y benchmarks para establecer una comparación formal; la model card únicamente compara contra su propia versión anterior v0.0.1 y contra el modelo base.

## Limitaciones y advertencias
- Idioma: `chinese`/`zh` significa cantonés; el modelo no reconoce `cantonese` ni `yue`. Hay que especificar el idioma en cada llamada; si no se indica, se comporta como la v0.0.5.
- Mandarín: la v0.0.6 añade `cmn`, pero la model card admite que ningún oyente ha confirmado que suene como la misma persona que la voz cantonesa; puede parecer ligeramente distinta. Ningún hablante nativo de mandarín ha evaluado el acento.
- Otros ocho idiomas (coreano, alemán, francés, ruso, español, japonés, portugués, italiano): nadie los ha escuchado; solo se han validado con reconocedores de voz automáticos. La model card avisa de que eso demuestra inteligibilidad de palabras, no naturalidad ni acento nativo.
- Duración máxima: mantener cada fragmento por debajo de unos 10 segundos de habla (unas 100 letras o 120 caracteres con espacios en lenguas europeas; unos 40 caracteres en mandarín; y unos 35 caracteres con puntuación en cantonés). Con el GGUF 4-bit, el cantonés también debe mantenerse en unos 35 caracteres.
- Truncamiento de frases largas: en los diez idiomas no cantoneses, cerca de 1 clip de cada 40 (8-bit) y 1 de cada 20 (4-bit) terminó antes de acabar la frase, en clips de 12-14 segundos. El modelo base no perdió ninguna palabra en esos 528 clips.
- GGUF 4-bit no apto para japonés, portugués e italiano: usar el archivo 8-bit en esos idiomas.
- Evaluación del Python: las pruebas automáticas se hicieron sobre los GGUF con `qwen3-tts.cpp`, no sobre la ruta Python (`peft`).
- Sesgos y alucinación: no hay información sobre sesgos evaluados; en un TTS este riesgo se traduce en posibles errores de pronunciación o prosodia no verificados fuera del cantonés.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` tiene licencia propia no detallada en la información; conviene revisar las condiciones del backbone antes de producción.
- Voz única: solo se documenta una voz femenina (`hk_voice_343`); no hay variantes de género ni de edad en la información disponible.
- En la model card se menciona una comparación humana que haya a ciegas en cantonés únicamente frente a la propia versión v0.0.1, no frente a voces comerciales.

## Enlaces
- Repositorio del modelo: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Versión GGUF (8-bit y 4-bit): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio del ejecutable `ggtts`: https://github.com/dandelion-love/ggtts
- Releases de `ggtts`: https://github.com/dandelion-love/ggtts/releases/latest
- Dataset de entrenamiento: https://huggingface.co/datasets/JackyHoCL/common_voice_22_yue
- Artículo potencialmente relacionado (identificador en las etiquetas): arxiv:2601.15621
- Detalles de pruebas y entrenamiento: `docs/MODEL_CARD.md` dentro del paquete (no se proporciona URL directa)
