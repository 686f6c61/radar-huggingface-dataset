# AnosVoldigoad1/PAI-LLM-Hub-Assets

## Resumen

PAI-LLM-Hub-Assets es un repositorio de assets (no un modelo único) publicado por AnosVoldigoad1 para el ecosistema PAI LLM Hub v1.0.0 y PAI Agent Studio v1.0.0. Contiene 38 paquetes de reconocimiento automático del habla (ASR) basados en TinyASR en cuantización INT4, junto con modelos auxiliares: detección de actividad de voz (Silero VAD), identificación de idioma (TinyLID), puntuación (TinyPAR) y un modelo KenLM bilingüe de 4-gramas propio para persa e inglés.

El objetivo es distribuir el motor ASR sin inflar el instalador: el binario nativo `tinyasr_pai.dll` (1,30 MB) se envía en el instalador de Windows y los paquetes de idioma (entre 28,7 y 37,9 MiB cada uno) se descargan bajo demanda con verificación SHA-256 y reanudación por HTTP Range. El paquete por defecto es `en-ru-uk.tzf.gz` (31,9 MiB), que reporta un 7,8 % de WER en FLEURS.

Es relevante para desarrolladores que necesitan ASR offline multilingüe en escritorio (especialmente Windows) con huella de disco mínima, cobertura de 38 paquetes que abarcan decenas de idiomas y un manifiesto centralizado (`manifest.json`) que facilita la gestión programática de descargas. El repositorio ocupa 0,1 GB y tiene licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (INT4) como motor ASR, con Silero VAD (ONNX), TinyLID, TinyPAR y KenLM de 4-gramas como componentes auxiliares |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | INT4 en los modelos TinyASR |
| Idiomas soportados | 38 paquetes que cubren mas de 60 codigos de idioma: en, ru, uk, fa, ar, es, it, pt, fr, de, zh, ja, ko, tr, az, am, be, bg, sr, hr, bs, sl, mk, bn, el, km, gu, pa, si, or, as, he, hi, mr, ur, hu, fi, et, id, ms, ka, hy, kk, ky, ku, lt, lv, mn, my, nl, sv, no, da, is, af, pl, cs, sk, ro, sq, ta, te, kn, ml, tg, th, lo, tk, tt, ba, uz, vi, yue |
| Licencia | Apache-2.0 (componentes: Silero VAD y GTCRN MIT) |
| Formato de pesos | Paquetes propios `.tzf.gz`, manifiesto `manifest.json`, ONNX para VAD, DLL nativa `tinyasr_pai.dll` |

## Arquitectura y entrenamiento

El repositorio agrupa modelos TinyASR en INT4 (autor upstream TelegramMessenger/TinyASR, repositorio `dkaraush/tinyasr`, Apache-2.0), un detector de actividad de voz Silero VAD exportado a ONNX (MIT), un modelo de mejora de voz GTCRN (MIT), y tres componentes propios de P.AI Studio: TinyLID para identificación de idioma, TinyPAR para puntuación y un KenLM bilingüe persa-inglés de 4-gramas bajo Apache-2.0. Los paquetes de idioma se agrupan por familias lingüísticas (por ejemplo `en-es-it-pt`, `pl-cs-sk`, `nl-sv-no-da-is-af`) y se combinan con los modelos auxiliares para una transcripción completa en local.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas internas de TinyASR en la información proporcionada. El único dato de entrenamiento o evaluación explícito es el WER del 7,8 % en FLEURS para el paquete por defecto `en-ru-uk`.

## Capacidades

- Reconocimiento automático del habla (ASR) offline con el motor nativo `tinyasr_pai.dll` (1,30 MB).
- ASR multilingüe mediante 38 paquetes, con soporte de más de 60 códigos de idioma (europeas, eslavas, asiáticas, africanas y de Asia central).
- Detección de actividad de voz con Silero VAD ONNX para segmentación y filtrado de silencios.
- Mejora de voz con GTCRN.
- Identificación automática de idioma con TinyLID.
- Puntuación automática de transcripciones con TinyPAR.
- Modelo de lenguaje KenLM de 4-gramas bilingüe persa-inglés para rescoring y mejora de transcripción en ese par de idiomas.
- Descarga on-demand con verificación SHA-256 y reanudación por HTTP Range.
- Pensado para despliegue en Windows (instalador) y uso offline.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling ni agentes: es un componente de ASR y assets.

## Casos de uso

- Dictado de voz en aplicaciones de escritorio: el desarrollador integra `tinyasr_pai.dll` y descarga el paquete de idioma adecuado (por ejemplo `en-es-it-pt`, 30,7 MiB) desde `manifest.json`, permitiendo dictado offline en Windows sin conexión.
- Subtitulado y transcripción de reuniones offline: combinación de Silero VAD para segmentar y TinyASR para transcribir, con TinyPAR para añadir puntuación.
- Atención al cliente multilingüe en entornos locales: los paquetes por familia lingüística (por ejemplo `en-fa`, con KenLM FA+EN) cubren conversaciones bilingües sin enviar audio a la nube.
- Sistemas en dispositivos con presupuesto de disco y red limitados: la arquitectura de descarga on-demand evita distribuir varios gigabytes de modelos; solo se descarga el paquete necesario (28-38 MiB).
- Identificación y transcripción de audio en entornos aislados: TinyLID detecta el idioma y la aplicación selecciona automáticamente el paquete TinyASR correspondiente, usando el binario nativo sin dependencias externas.
- Pipelines de postprocesado de audio para investigación: la verificación SHA-256 y el manifiesto permiten reproducibilidad en conjuntos de pruebas, y los modelos auxiliares (VAD, LID, puntuación) se pueden usar por separado.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de dictado y comandos de voz para personas con dificultades motoras, aprovechando el bajo tamaño de los paquetes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLEURS WER (paquete `en-ru-uk` por defecto) | 7,8 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos se empaquetan en INT4 y en paquetes de 28,7-37,9 MiB, lo que sugiere ejecución en CPU.
- GPU recomendadas: no aplica; no se especifica aceleración por GPU. Runtime nativo `tinyasr_pai.dll` de 1,30 MB orientado a CPU.
- Ocupación en disco: aproximadamente 0,1 GB para el repositorio completo; cada paquete de idioma añade 28,7-37,9 MiB.
- Opciones de despliegue: integración con PAI LLM Hub v1.0.0 y PAI Agent Studio v1.0.0; descarga mediante `manifest.json` con SHA-256 y HTTP Range. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAI-LLM-Hub-Assets (TinyASR INT4 packs) | Suite de assets ASR offline | Paquetes 28,7-37,9 MiB; DLL 1,30 MB | 38 paquetes, más de 60 códigos | Apache-2.0 (VAD y GTCRN MIT) | Hugging Face (AnosVoldigoad1) |
| Whisper (OpenAI) small/base | Modelo ASR | 39-244 millones de parámetros según variante | ~99 idiomas | MIT | Hugging Face, amplia comunidad |
| Silero VAD (snakers4) | VAD, no ASR | no disponible | no aplica | MIT | GitHub |
| Wav2Vec2 / MMS (Meta) | ASR | cientos de millones | más de 1000 en MMS | MIT o CC-BY-NC según modelo | Hugging Face |

La comparación directa con Whisper o MMS no está respaldada por datos publicados en la información disponible; solo el WER de 7,8 % en FLEURS del paquete por defecto es un dato objetivo. La principal diferencia es el modelo de distribución: PAI-LLM-Hub-Assets reparte el ASR por paquetes de idioma en lugar de un único modelo grande.

## Limitaciones y advertencias

- No se han publicado detalles de sesgo, composición del dataset ni evaluación por idioma; los resultados pueden variar mucho entre los 38 paquetes.
- Solo hay un dato cuantitativo de rendimiento (7,8 % WER en FLEURS para `en-ru-uk`); no hay números para el resto de idiomas.
- Riesgo de alucinación y errores de transcripción inherentes a modelos ASR de pequeño tamaño e INT4; se recomienda validación en dominio.
- No es un LLM: no ofrece generación de texto, razonamiento, tool calling ni agentes.
- En la información proporcionada no hay confirmación del soporte oficial de Windows más allá de la mención del instalador; el soporte de Linux o macOS no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero los componentes de terceros (Silero VAD, GTCRN bajo MIT; TinyASR bajo Apache-2.0) deben mantenerse con sus atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto recién publicado sin comunidad ni historial que avale estabilidad.
- La fecha de creación y actualización (2026-12-31) indica un lanzamiento muy reciente; pueden aparecer cambios en `manifest.json` o en los paquetes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnosVoldigoad1/PAI-LLM-Hub-Assets
- Upstream TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Silero VAD: https://github.com/snakers4/silero-vad
- GTCRN: https://github.com/Xiaobin-Rong/gtcrn
- Manifiesto: `manifest.json` dentro del repositorio (https://huggingface.co/AnosVoldigoad1/PAI-LLM-Hub-Assets/blob/main/manifest.json)
