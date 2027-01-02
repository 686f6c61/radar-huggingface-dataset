# HerrStolzier/tinyasr-dach-v2

## Resumen

OpenDictate-TinyASR-DACH v2 es una familia de modelos de reconocimiento automático del habla (ASR) en streaming, diseñada para ejecutarse íntegramente en dispositivo (on-device) sin conexión. Lo desarrolla HerrStolzier y se distribuye bajo licencia Apache-2.0, con foco específico en la región DACH (Alemania, Austria y Suiza), cubriendo alemán estándar, alemán suizo, francés e inglés.

El paquete incluye tres variantes cuantizadas en INT4: un modelo "allrounder" para DACH (31 MB), un especialista en alemán suizo (31 MB) y un modelo bilingüe alemán-inglés (35 MB), junto con un modelo auxiliar Silero VAD v5 en ONNX. La arquitectura combina Zapformer y Zipformer en un formato de pesos propietario TZF (INT4), pensado para el runtime `tinyasr` escrito en C/Rust/WebAssembly, con soporte para CPU, ARM64 NEON/i8mm, AVX2 y WASM.

Su relevancia radica en el tamaño extremadamente reducido (31-35 MB de descarga, unos 49 MB de RAM en ejecución) y en su rendimiento en tiempo real sobre dispositivos móviles: 48,2 veces más rápido que tiempo real en un Pixel 11 Pro XL y 226 ms de latencia de fin de habla a texto insertado en un iPhone 15. Esto lo posiciona para dictado offline, subtitulado local y asistentes de voz en entornos con restricciones de memoria o privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer / Zipformer (ASR en streaming), formato TZF con cuantizacion INT4 |
| Parametros totales | No disponible (no se publica el recuento de parametros; el tamano de descarga es de 31-35 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de ASR en streaming; ventana de audio no especificada) |
| Tipos de cuantizacion | INT4 (TZF5 INT4 en allrounder y suizo; TZF7 INT4 en bilingue) |
| Idiomas soportados | Aleman (de), aleman suizo (gsw), frances (fr), ingles (en) |
| Licencia | Apache-2.0 (modelo Silero VAD auxiliar bajo MIT) |
| Formato de pesos | TZF (formato propio para runtime `tinyasr`), modelo auxiliar en ONNX |

## Arquitectura y entrenamiento

La arquitectura se basa en Zapformer y Zipformer, dos diseños de transformador eficiente orientados a ASR en streaming. La variante principal emplea una mezcla de pesos ("WiSE-FT Model Soup") con separación de subsistemas, cuantizada a INT4 en formato TZF5; la variante bilingüe usa Zapformer v10 en formato TZF7 INT4. No se publican detalles sobre el número de parámetros, la composición del dataset de entrenamiento ni el número de tokens de audio procesados.

Según la model card, los datos de atribución proceden de conjuntos con licencias CC0-1.0, CC-BY-4.0 y MIT, sin datos no comerciales ni con licencia copyleft. Se menciona el uso de cuantización consciente del entrenamiento (QAT) en la variante allrounder. No consta información sobre RLHF, DPO u otras técnicas de alineación. Entre las características técnicamente destacables están la decodificación en streaming con previsualizaciones parciales palabra a palabra y el potenciado de vocabulario BPE personalizado mediante `tinyasr_session_set_context`.

## Capacidades

- Reconocimiento automático del habla en streaming y en modo offline, sin dependencia de servicios en la nube.
- Soporte multilingüe para alemán estándar, alemán suizo (Schweizerdeutsch), francés e inglés.
- Previsualizaciones parciales en streaming palabra a palabra durante la transcripción.
- Detección de actividad de voz (VAD) integrada mediante el modelo auxiliar Silero VAD v5.
- Potenciado de vocabulario personalizado mediante contexto BPE (`tinyasr_session_set_context`).
- Ejecución en múltiples plataformas: CPU, ARM64 con NEON/i8mm, x86 con AVX2 y WebAssembly.
- Integración en dictado de teclado en móvil (probado en iPhone 15) y en CLI de OpenDictate Linux.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni agentes.

## Casos de uso

- Dictado offline en móvil: el modelo allrounder o el especialista suizo se integran en el teclado del dispositivo y transcriben voz a texto sin conexión, con 226 ms de latencia extremo a extremo en iPhone 15 y 24 MB de RAM, lo que resulta adecuado para usuarios preocupados por la privacidad.
- Subtitulado en directo para alemán y suizo-alemán: la decodificación en streaming con previsualizaciones parciales permite generar subtítulos locales en videollamadas o eventos presenciales en la región DACH sin enviar audio a servidores externos.
- Asistentes de voz en dispositivos embebidos: con 49 MB de RAM y arquitectura ARM64 eficiente, puede embeberse en dispositivos con recursos limitados (electrodomésticos, terminales industriales, wearables) mediante el runtime `tinyasr` en C o Rust.
- Aplicaciones web con reconocimiento de voz local: la compilación a WebAssembly permite transcripción en el navegador sin backend de ASR, usando el modelo de 31 MB como recurso descargable.
- Notas de voz y transcripción de reuniones en entornos con conectividad intermitente: la ejecución completamente offline garantiza disponibilidad en campo, aviones o zonas rurales, con detección de voz para segmentar intervenciones.
- Pipeline de transcripción para contenido grabado en DACH: el modelo bilingüe alemán-inglés (35 MB) cubre contenido mixto de podcasts o entrevistas, con WER de 11,51 % en alemán estándar y 31,91 % en suizo-alemán en la suite de 30 clips.
- Control de voz en aplicaciones de escritorio Linux: el CLI de OpenDictate (`opendictate live`) permite dictado continuo en editores o terminales sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la suite congelada DACH v2 de 300 clips y pruebas en vivo (Pixel 11 Pro XL e iPhone 15):

| Modelo | Tamano | WER global (300 clips) | Hochdeutsch | Osterreich | Raum-Mikrofon | Quiet (-21 dB) | Schweizerdeutsch | `<unk>` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenDictate-TinyASR-DACH v1 | 31 MB | 14,69 % (14,89 % en vivo) | 6,79 % | 10,72 % | 7,39 % | 8,67 % | 34,57 % | 0 |
| `opendictate-tinyasr-dach-v2.tzf.gz` (QAT Allrounder) | 31 MB | 13,49 % | 6,42 % | 8,77 % | 6,65 % | 8,46 % | 32,21 % | 0 |
| `opendictate-tinyasr-dach-v2-schweiz.tzf.gz` | 31 MB | 13,37 % (13,27 % en vivo) | 6,05 % (en vivo) | 9,09 % | 6,90 % | 8,89 % | 29,84 % | 0 |
| `opendictate-tinyasr-dach-en-v2.tzf.gz` (bilingüe DE+EN) | 35 MB | 16,05 % (30 clips) | 11,51 % | — | 14,04 % | — | 31,91 % | 0 |

Rendimiento en dispositivo:
- Google Pixel 11 Pro XL (CPU ARM64): carga en frío de 603 ms, 49,1 MB de RAM, 48,2× más rápido que tiempo real.
- Apple iPhone 15 (CPU A16, dictado en teclado): 226 ms desde fin de habla hasta texto insertado, 24 MB de RAM para el teclado.

No se han publicado resultados de benchmarks comparativos con modelos externos (Whisper, wav2vec, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 49 MB de RAM en ejecución en el modelo allrounder (medido en Pixel 11 Pro XL con `tinyasr`); 24 MB para el flujo de dictado en teclado de iPhone 15. El tamaño en disco de cada variante es de 31-35 MB en INT4.
- GPU recomendadas: no se requiere GPU; la ejecución está optimizada para CPU con SIMD (ARM64 NEON/i8mm, AVX2) y también para WebAssembly.
- Cabe en cualquier dispositivo consumer con al menos ~50 MB de memoria libre, incluidos móviles, Raspberry Pi y navegadores.
- Opciones de despliegue: runtime `tinyasr` (C, Rust, WebAssembly), CLI de OpenDictate Linux (`opendictate model download tinyasr`, `opendictate settings model tinyasr`, `opendictate live`) y CLI autónomo `tinyasr transcribe` con `silero_vad.onnx`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,2× tiempo real en Pixel 11 Pro XL; 603 ms de carga en frío; 226 ms de latencia extremo a extremo de dictado en iPhone 15.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| OpenDictate-TinyASR-DACH v2 | 31-35 MB de descarga | No disponible | de, gsw, fr, en | Apache-2.0 | WER 13,37-13,49 % global DACH |
| OpenDictate-TinyASR-DACH v1 | 31 MB | No disponible | de, gsw | Apache-2.0 | WER 14,69 % global DACH |
| Whisper (modelos del mismo orden de tamano) | No disponible en esta información | No disponible | Multilingüe general | MIT (Tiny, Base) / otros según tamaño | No disponible en esta información |

La comparativa con alternativas externas no está disponible en la información proporcionada; los propios datos de la model card solo permiten comparar v2 con v1 de la misma familia.

## Limitaciones y advertencias

- El WER en alemán suizo (29,84-32,21 %) sigue siendo muy superior al de Hochdeutsch (6,05-6,42 %), por lo que las transcripciones de dialecto suizo requieren revisión o el modelo especialista.
- No se dispone de datos sobre sesgos lingüísticos, acentos regionales fuera de DACH ni sesgos demográficos.
- El riesgo de alucinación no se ha evaluado explícitamente; en ASR, los modelos pueden insertar palabras no pronunciadas en audio ruidoso, algo que no está cuantificado en la model card.
- El modelo atiende francés e inglés según la metadata, pero no se publican métricas de WER para francés, y las de inglés se limitan al modelo bilingüe alemán-inglés (en alemán estándar, 11,51 %).
- La licencia Apache-2.0 permite uso comercial; el modelo auxiliar Silero VAD está bajo MIT. La atribución de datasets incluye CC0-1.0, CC-BY-4.0 y MIT, sin datos copyleft ni no comerciales, pero conviene revisar `NOTICE` por obligaciones de atribución.
- El formato de pesos TZF es propietario del runtime `tinyasr`; no hay conversión documentada a GGUF, ONNX (salvo el VAD) ni otros formatos estándar, lo que limita la portabilidad fuera de ese ecosistema.
- Es un modelo de ASR puro: no ofrece capacidades de razonamiento, tool calling ni generación de texto libre.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte comunitario y la validación externa son inexistentes a día de hoy.

## Enlaces

- Hugging Face: https://huggingface.co/HerrStolzier/tinyasr-dach-v2
- Repositorio del runtime `tinyasr`: https://github.com/dkaraush/tinyasr
- Releases en GitHub de OpenDictate: https://github.com/HerrStolzier/OpenDictate/releases/tag/tinyasr-dach-v2.0.0
