# datmt24/tiny-voca-vi

## Resumen

Tiny Voca Vi (Pocket Voices) es un modelo de síntesis de voz (text-to-speech) extremadamente compacto desarrollado por el usuario datmt24. El modelo de vietnamita, con aproximadamente 5 millones de parámetros y un peso de 10 a 15 MB, convierte fonemas en audio mono a 24 kHz mediante ONNX Runtime, lo que permite ejecutarlo en el navegador con WebAssembly o en la CPU de un portátil sin GPU dedicada. Forma parte de una familia multilingüe (inglés, vietnamita, japonés, coreano y mandarín) con un modelo por idioma y varias voces por archivo.

El modelo resuelve un problema concreto: la síntesis de voz local con huella mínima, orientada a aplicaciones web donde no es viable descargar modelos de cientos de megabytes ni depender de servicios en la nube. Su relevancia radica en la combinación de tamano (5 M de parámetros), formato (ONNX con cuantización fp16) y soporte multi-hablante en un único archivo, lo que facilita el despliegue en entornos con recursos muy limitados.

La versión vietnamita (v0.2.3 en adelante) ofrece voces masculina y femenina; las versiones 0.2 a 0.2.2 incluían tres voces femeninas. El repositorio completo ocupa 0.3 GB e incluye pesos en PyTorch, archivos ONNX, muestras de audio y reportes de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en fonemas con salida de audio a 24 kHz; detalles de la arquitectura no especificados) |
| Parámetros totales | aproximadamente 5 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de fonemas, no texto libre) |
| Tipos de cuantización | fp16 (archivo `model_fp16.onnx`); otros formatos no disponibles |
| Idiomas soportados | vietnamita (norte) en este modelo; la familia cubre en, vi, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), PyTorch checkpoints, JavaScript frontend (normalizador de texto y G2P) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de red, capas, mecanismo de atención o decodificador). Se sabe que el modelo recibe fonemas como entrada —no texto crudo— y genera audio mono a 24 kHz, con un contrato de entrada/salida documentado en `docs/ONNX_CONTRACT.md` del repositorio de código. El pipeline de inferencia requiere un frontend en JavaScript que realiza la normalización de texto y la conversión grafema-fonema (G2P) antes de invocar el modelo ONNX.

El entrenamiento se realizó sobre voz generada por VoxCPM2 (licencia Apache-2.0) a partir de texto de fuentes públicas; no se emplearon grabaciones de personas reales. No se dispone de datos sobre número de tokens, composición del dataset, ni uso de RLHF o DPO. El modelo vietnamita tiene un historial de versiones documentado en `vi.md`, con cambios entre las versiones 0.2 y 0.2.3 en el número y tipo de voces.

## Capacidades

- Síntesis de voz a partir de fonemas con salida mono a 24 kHz.
- Soporte multi-hablante: voces masculina y femenina en vietnamita (v0.2.3+); tres voces femeninas en versiones anteriores (0.2 a 0.2.2).
- Ejecución en navegador mediante ONNX Runtime y WebAssembly, sin servidor.
- Ejecución en CPU de portátil sin GPU.
- Frontend JavaScript incluido para normalización de texto y G2P (conversión grafema-fonema).
- Múltiples idiomas en la familia (en, vi, ja, ko, zh), un modelo por idioma.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Lectura por voz en aplicaciones web: el modelo puede integrarse en una página mediante ONNX Runtime y WASM para leer contenido dinámico en vietnamita sin enviar texto a un servidor, gracias a su tamano de 10 a 15 MB y su ejecución en CPU.
- Accesibilidad en navegador: permite ofrecer lectura de pantalla para usuarios con discapacidad visual en entornos donde no hay acceso a APIs de TTS en la nube, al ejecutarse completamente en el cliente.
- Asistentes de voz offline en dispositivos de bajo consumo: su huella de 5 M de parámetros permite desplegarlo en Raspberry Pi o portátiles sin GPU para respuestas habladas en vietnamita.
- Generación de audio para prototipos y demos: con varias voces por archivo y muestras incluidas en el repositorio, es adecuado para crear avisos, narraciones o contenido de prueba en fase de desarrollo.
- Aplicaciones educativas de aprendizaje de idiomas: permite generar pronunciaciones sintéticas en vietnamita para ejercicios de escucha, aunque la calidad debe validarse con hablantes nativos.
- Contenido sintético etiquetado: generación de narraciones para vídeos o presentaciones internas donde se requiere marcar explícitamente el audio como generado por IA.
- Integración en pipelines de CI/CD para pruebas de audio: al ser un modelo pequeño y determinista en formato ONNX, puede usarse para generar fixtures de audio en tests automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comprobaciones cualitativas y de reconocimiento automático: para el vietnamita remite a `vi.md` para puntuaciones por versión; para otras lenguas de la familia se reportan errores de Whisper (CER/WER) pero no hay métricas publicadas para la versión vietnamita en esta ficha.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia en CPU; en GPU, el modelo de 5 M de parámetros y 10 a 15 MB en fp16 cabe en cualquier GPU con menos de 1 GB de memoria disponible.
- GPU recomendadas: no requiere GPU; funciona en CPU de portátil y en navegador con WASM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (incluso integradas) y en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (nativo y WASM en navegador), según la documentación del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput: no disponibles en la información proporcionada; depende del hardware y del frontend G2P en JavaScript.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tiny Voca Vi | ~5 M | no aplica | Apache-2.0 | Hugging Face + demo WASM | TTS vietnamita, multi-hablante, ONNX |
| VoxCPM2 | no disponible | no disponible | Apache-2.0 | usado como generador de datos de entrenamiento | No es un TTS comparable directamente; se cita como fuente de audio sintético |
| Alternativas TTS en navegador | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente para establecer comparativas cuantitativas con otros modelos TTS de tamano similar; los datos de benchmarks de terceros no están incluidos en la documentación disponible.

## Limitaciones y advertencias

- Calidad no validada por hablantes nativos en vietnamita: la model card remite a `vi.md` para puntuaciones y versiones, pero no confirma revisión nativa; en otras lenguas de la familia se reporta ausencia de revisión nativa y calidad inferior (japonés entrenado con ~1,4 h por voz).
- Riesgo de artefactos y errores de pronunciación: al ser un modelo de ~5 M de parámetros entrenado sobre audio sintético, la fidelidad prosódica y la naturalidad son limitadas.
- Entrada restringida a fonemas: no acepta texto libre directamente; requiere el frontend JavaScript de normalización y G2P incluido, lo que añade dependencias al despliegue.
- Sesgos: al entrenarse con texto de fuentes públicas y voz generada por VoxCPM2, puede heredar sesgos de pronunciación y vocabulario de esas fuentes; no se documentan análisis de sesgo.
- Restricciones de uso: la licencia Apache-2.0 permite uso comercial, pero la model card prohíbe explícitamente usar las voces para suplantar personas, fraude o desinformación.
- Etiquetado obligatorio: todo el audio generado es sintético y debe marcarse como generado por IA.
- Dependencia de licencias de terceros: el texto y los diccionarios empleados se documentan en `THIRD_PARTY_LICENSES.md` y `onnx/en/THIRD_PARTY_LICENSES.md`; conviene revisarlos antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de adopción ni de pruebas en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/datmt24/tiny-voca-vi
- Repositorio de código y scripts de entrenamiento: https://github.com/datmt/tiny-voca-vi
- Demo en navegador (GitHub Pages): https://datmt.github.io/tiny-voca-vi/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/datmt24/tiny-voca-vi
- Model card vietnamita completa: `vi.md` en el repositorio
- Contrato ONNX: `docs/ONNX_CONTRACT.md` en el repositorio de código
