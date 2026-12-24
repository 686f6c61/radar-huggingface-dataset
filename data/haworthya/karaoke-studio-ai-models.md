# Haworthya/Karaoke-studio-ai-models

## Resumen

Karaoke Studio AI models es un repositorio de paquetes de modelos en formato ONNX destinados a una aplicación Android de karaoke (Karaoke Studio AI). El repositorio no contiene un modelo único, sino un conjunto de artefactos convertidos y empaquetados para ejecución local en el dispositivo: separación de voz e instrumental (UVR MDX-Net), alineamiento de letras con wav2vec2, reconocimiento de voz con Whisper small y traducción en→pt-BR con OPUS-MT.

El objetivo es que la aplicación descargue los paquetes por idioma bajo demanda (portugués o inglés) desde Hugging Face, de modo que el instalador permanezca en torno a 15 MB y el procesamiento se realice íntegramente en local, sin conexión a internet tras la descarga. El repositorio ocupa aproximadamente 0,6 GB y se actualiza mediante un manifiesto versionado (`manifesto-modelos-v1.json`) con tamaños, hashes SHA-256 y URLs fijadas a un commit.

Su relevancia radica en el patrón de distribución: modelos pequeños, cuantizados (q4f16, int8) y verificados por hash para inferencia offline en móvil, con separación estricta entre los pesos redistribuidos en Hugging Face y los que se descargan de la fuente oficial del proyecto UVR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de modelos: MDX-Net (UVR), wav2vec2 (XLSR-53 y base-960h), Whisper small (whisper.cpp), OPUS-MT (transformer seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (wav2vec2 XLSR-53 portugués), int8 (wav2vec2 base-960h inglés), formatos propios de whisper.cpp y OPUS-MT no detallados |
| Idiomas soportados | portugués, inglés (con traducción en→pt-BR) |
| Licencia | no disponible para el repositorio en conjunto; componentes individuales: Apache-2.0 (wav2vec2, OPUS-MT), MIT (Whisper, whisper.cpp, ONNX Runtime), UVR MDX-Net no redistribuido |
| Formato de pesos | ONNX (paquetes descargados por la app), más pesos UVR obtenidos de `TRvlvr/model_repo` |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro pipelines independientes, no un modelo único. La separación de voz e instrumental emplea la arquitectura MDX-Net de KUIELab (modelos UVR MDX-Net 9482 y Voc_FT); los pesos no se redistribuyen en este repositorio ni en Hugging Face, sino que la aplicación los descarga directamente de `TRvlvr/model_repo`. El alineamiento de letras en portugués usa `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese` convertido a q4f16; el alineamiento en inglés usa `facebook/wav2vec2-base-960h` convertido a ONNX int8. El reconocimiento de voz se apoya en Whisper small mediante whisper.cpp. La traducción en→pt-BR emplea OPUS-MT de Helsinki-NLP.

No se documentan datos de entrenamiento, número de tokens, composición de dataset ni procesos de RLHF/DPO: los modelos base son preentrenados por terceros y aquí solo se han convertido y cuantizado. El autor indica que las reconversiones de inglés y traducción se rehicieron desde la fuente con equivalencia comprobada (logits idénticos en la música de referencia, alineamiento con delta 0 ms, traducción idéntica en las líneas de prueba y tokenizer generado desde la fuente).

## Capacidades

- Separación de voz e instrumental a partir de una mezcla de audio (UVR MDX-Net).
- Alineamiento temporal de letras sobre la música, en portugués (wav2vec2 XLSR-53) y en inglés (wav2vec2 base-960h).
- Reconocimiento de voz en inglés con Whisper small.
- Traducción automática inglés → portugués de Brasil con OPUS-MT.
- Inferencia completamente local y offline en dispositivo Android una vez descargados los paquetes.
- Actualización incremental archivo a archivo con reanudación de descargas, verificación SHA-256 y activación solo tras descarga completa.
- Rollback por versión: las versiones antiguas no se eliminan y el manifiesto puede apuntar de vuelta a una versión previa.
- No se declaran capacidades de generación de texto general, razonamiento, tool calling ni agentes.

## Casos de uso

- Separación de pistas en karaoke en móvil: el paquete `comum` (96,5 MB) descarga los modelos UVR desde la fuente oficial y la aplicación genera la pista instrumental en el dispositivo, sin enviar el audio a servidores.
- Alineamiento de letras sincronizadas en portugués: el paquete `pt` (196,6 MB) usa wav2vec2 XLSR-53 cuantizado a q4f16 para marcar los tiempos de cada palabra o línea sobre la música.
- Alineamiento y transcripción en inglés: el paquete `en` (400,0 MB) combina wav2vec2 base-960h int8 para el alineamiento con Whisper small para el reconocimiento de voz.
- Traducción automática de letras en inglés a portugués de Brasil: OPUS-MT incluido en el paquete `en` traduce las líneas reconocidas para mostrarlas sincronizadas en el idioma del usuario.
- Distribución ligera de aplicaciones Android: los paquetes por idioma se descargan bajo demanda (293 MB en portugués y 496 MB en inglés sumando el paquete común), manteniendo el instalador en torno a 15 MB.
- Actualización de modelos en producción móvil: el manifiesto versionado con SHA-256 por archivo permite desplegar nuevas conversiones sin reinstalar la aplicación y revertir apuntando el manifiesto a la versión anterior.
- Uso en entornos sin conectividad: tras la descarga inicial, todo el procesamiento de audio se ejecuta en local, lo que encaja en escenarios de movilidad o redes intermitentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta verificaciones de equivalencia de las conversiones: logits idénticos frente al modelo anterior en la música de referencia, alineamiento con delta de 0 ms en inglés y traducción idéntica en las líneas de prueba.

## Requisitos de hardware

- Inferencia pensada para CPU/GPU móvil en Android mediante ONNX Runtime y whisper.cpp; no se especifican requisitos mínimos de RAM ni de VRAM.
- Tamaño de los paquetes descargados: `comum` 96,5 MB, `pt` 196,6 MB, `en` 400,0 MB; ocupación total aproximada en el dispositivo de 293 MB (portugués + común) o 496 MB (inglés + común).
- No se documentan GPU recomendadas ni requisitos de VRAM para ejecución en servidor.
- Opciones de despliegue declaradas: aplicación Android con ONNX Runtime y whisper.cpp; no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Aspecto | Karaoke Studio AI models | whisper.cpp (Whisper small) | UVR MDX-Net (original) |
|---|---|---|---|
| Naturaleza | Paquete de modelos ONNX para una app Android | Motor de inferencia con pesos Whisper | Modelos de separación vocal |
| Idiomas | Portugués, inglés (con traducción en→pt-BR) | Multilingüe | Independiente del idioma |
| Formato | ONNX q4f16 / int8 y pesos whisper.cpp | ggml | Pesos propios |
| Licencia | No disponible en conjunto; componentes Apache-2.0 y MIT | MIT | No redistribuido |
| Distribución | Descarga por idioma con manifiesto y SHA-256 | Binarios y pesos en repositorios públicos | Fuente oficial `TRvlvr/model_repo` |

## Limitaciones y advertencias

- El repositorio no documenta licencia propia; cualquier uso comercial debe revisar las licencias individuales de los componentes (Apache-2.0 para wav2vec2 y OPUS-MT, MIT para Whisper, whisper.cpp y ONNX Runtime) y las condiciones de los pesos UVR, que no se redistribuyen aquí.
- El manifiesto no tiene firma digital Ed25519: la aplicación verifica los SHA-256 declarados, pero no hay garantía criptográfica de que los hashes procedan de una fuente confiable.
- Los modelos cubren únicamente portugués e inglés; no hay soporte declarado para otros idiomas ni para traducción a idiomas distintos del portugués de Brasil.
- No se han publicado benchmarks ni métricas de calidad o latencia, por lo que no es posible estimar el rendimiento de forma objetiva.
- La cuantización q4f16 e int8 implica una degradación potencial frente a los modelos originales en float; el autor solo reporta equivalencia en pruebas concretas.
- La arquitectura, el número de parámetros y la longitud de contexto no están documentados; el repositorio es un conjunto de artefactos de distribución, no una ficha de modelo convencional.
- Riesgo de alucinación y sesgos: no evaluados ni documentados para este conjunto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Haworthya/Karaoke-studio-ai-models
- Modelo de alineamiento en portugués: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese
- Modelo de alineamiento en inglés: https://huggingface.co/facebook/wav2vec2-base-960h
- Pesos de separación vocal (fuente oficial UVR): https://huggingface.co/TRvlvr/model_repo
- Proyecto Ultimate Vocal Remover: no disponible en la información proporcionada
- Repositorio GitHub con el espejo del manifiesto: no disponible en la información proporcionada
