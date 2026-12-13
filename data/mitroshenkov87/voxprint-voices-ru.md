# Mitroshenkov87/voxprint-voices-ru

## Resumen

VoxPrint open Russian voices es una colección de adaptadores LoRA para el modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base, publicada por el usuario Mitroshenkov87. Cada adaptador clona la voz de un lector concreto de LibriVox a partir de una grabación de dominio público, lo que permite generar audio con timbre y cadencia similares a los del lector original en ruso. La colección está pensada como complemento del proyecto VOXPrint AI Audiobook Builder, una aplicación de código abierto para construir audiolibros.

El repositorio ocupa 1,0 GB e incluye seis voces activas (tres masculinas y tres femeninas) más seis voces retiradas que se conservan por compatibilidad con versiones antiguas de la aplicación. Cada voz se distribuye como un paquete ZIP descargable por la app, con su propia model card y sumas SHA-256 en un fichero `SHA256SUMS.txt`. Los pesos se publican en formato safetensors y la licencia es CC0-1.0, lo que permite uso comercial sin restricciones.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de ajuste fino mediante LoRA sobre un modelo TTS de 1,7B parámetros; por otro, ilustra las implicaciones legales y éticas de clonar voces a partir de grabaciones de dominio público, un terreno con matices que conviene conocer antes de desplegar el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen3-TTS-12Hz-1.7B-Base (modelo TTS base de Qwen) |
| Parametros totales | 1,7B en el modelo base; el tamaño de los adaptadores LoRA no se detalla |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (adaptadores LoRA); paquetes ZIP por voz para la app |

## Arquitectura y entrenamiento

El modelo base es Qwen3-TTS-12Hz-1.7B-Base, un sistema de text-to-speech de Qwen con una frecuencia de tokenización de audio de 12 Hz y 1,7 mil millones de parámetros. Sobre él se han entrenado adaptadores LoRA, un mecanismo de ajuste fino de bajo rango que congela los pesos originales e inyecta matrices de rango reducido en determinadas capas, reduciendo drásticamente el coste de entrenamiento y el tamaño del artefacto resultante.

Según la model card, cada voz se entrenó exclusivamente a partir de una lectura en solitario de LibriVox de dominio público. No se especifican el número de tokens de audio, la composición exacta del dataset, la duración de las grabaciones ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la configuración de entrenamiento (rango del LoRA, capas objetivo, hiperparámetros). Las voces conservan el ritmo natural del lector original, con velocidades declaradas entre aproximadamente 738 y 856 caracteres por minuto.

## Capacidades

- Síntesis de voz en ruso con clonación de timbre y cadencia de lectores concretos de LibriVox.
- Seis voces activas: tres masculinas (Seremet, Chulsky, Tovarisch) y tres femeninas (Ponomarenko, Solokha, Xenium).
- Ritmos de lectura diferenciados: voces de ritmo medio (unas 738-758 caracteres/minuto) y voces de ritmo vivo (unas 852-856 caracteres/minuto).
- Integración directa con la aplicación VOXPrint AI Audiobook Builder mediante paquetes ZIP descargables.
- Verificación de integridad de los paquetes mediante sumas SHA-256.
- Compatibilidad con versiones antiguas de la app a través de seis voces retiradas (Levi, Natan, Shimon, Miriam, Rivka, Noa).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; se trata de un modelo estrictamente TTS.

## Casos de uso

- Producción de audiolibros en ruso: la app VOXPrint descarga el paquete de la voz elegida y sintetiza el texto capítulo a capítulo; la variedad de timbres y ritmos permite asignar voces distintas a narradores o personajes.
- Narración de cuentos infantiles y literatura clásica rusa: las voces se entrenaron con lecturas de Tolstói, Chéjov, Pushkin, Turguénev o Afanásiev, por lo que su prosodia encaja con ese registro literario.
- Generación de contenido educativo en ruso: lecciones, cursos o materiales de aprendizaje con una voz consistente y natural para audios de larga duración.
- Doblaje y locución de bajo coste: al ser CC0-1.0, se puede usar comercialmente para locuciones publicitarias, vídeos corporativos o pódcast sin pagar derechos de licencia.
- Prototipado de asistentes de voz en ruso: el modelo sirve para validar interfaces conversacionales antes de invertir en una voz comercial.
- Investigación en clonación de voz y TTS de bajo rango: los adaptadores LoRA son un caso de estudio útil para comparar técnicas de ajuste fino sobre modelos TTS de 1,7B parámetros.
- Archivado y accesibilidad: conversión de textos rusos a audio para personas con discapacidad visual o para consumo en movilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo TTS de 1,7B parámetros en precisión completa requiere del orden de 3-4 GB solo para los pesos, más memoria para el códec de audio y el estado de decodificación. Los adaptadores LoRA añaden una sobrecarga pequeña.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría esperar funcionamiento en GPUs de consumo con 8 GB o más de VRAM, pero no hay confirmación oficial.
- ¿Cabe en GPU de consumo? Probablemente sí para el modelo base de 1,7B, pero no se documenta en la model card.
- Opciones de despliegue: la vía prevista es la aplicación VOXPrint AI Audiobook Builder, que descarga los paquetes ZIP. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxPrint open Russian voices | 1,7B (base) + LoRA | no disponible | Ruso | CC0-1.0 | Hugging Face, 0 descargas |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | Multilingüe (según modelo base) | según Qwen | Hugging Face |
| XTTS-v2 (Coqui) | ~467M | no disponible | Multilingüe | Coqui Public Model License (no comercial) | Hugging Face |
| VITS / MMS-TTS (Meta) | variable | no disponible | Multilingüe | CC-BY-NC o similar | Hugging Face |

La comparativa con XTTS-v2 y MMS-TTS es orientativa: son alternativas de TTS multilingüe con clonación de voz, pero no se dispone de datos de rendimiento comparables en la información proporcionada. La ventaja principal de VoxPrint es su licencia CC0-1.0, que permite uso comercial sin restricciones, frente a licencias no comerciales habituales en otros modelos TTS.

## Limitaciones y advertencias

- Solo soporta ruso; no se documentan otros idiomas.
- El modelo base Qwen3-TTS-12Hz-1.7B-Base no se describe en detalle en la model card: se desconocen contexto, cuantizaciones y requisitos exactos.
- Las voces clonan el timbre de lectores reales de LibriVox. Aunque las grabaciones son de dominio público, el uso de la identidad vocal de una persona puede tener implicaciones legales y éticas en algunas jurisdicciones; la model card aclara que el nombre de la voz no implica el respaldo del lector.
- Riesgo de alucinación o artefactos en la síntesis: no se documentan métricas de calidad (MOS, WER) ni pruebas de robustez ante textos largos, números, siglas o puntuación compleja.
- No se detalla el proceso de entrenamiento (datos, hiperparámetros, evaluación), lo que dificulta reproducir o auditar los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni retroalimentación de la comunidad.
- Las voces retiradas se mantienen solo por compatibilidad; no se recomienda su uso en nuevos desarrollos.
- No se especifican restricciones adicionales de licencia más allá de CC0-1.0, pero conviene verificar la licencia del modelo base Qwen3-TTS antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Mitroshenkov87/voxprint-voices-ru
- Repositorio de la aplicación VOXPrint AI Audiobook Builder: https://github.com/Mitroshenkov87/voxprint-audiobook-builder
- Modelo base Qwen3-TTS-12Hz-1.7B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Grabación de origen de la voz Seremet (Tolstói, «Детство»): https://librivox.org/childhood-2-by-leo-tolstoy/
- Grabación de origen de la voz Chulsky (Leskov, relatos navideños): https://librivox.org/yuletide-stories-by-nikolai-leskov/
- Grabación de origen de la voz Tovarisch (Turguénev, «Записки охотника»): https://librivox.org/zapiski-ohotnika-by-ivan-turgenev/
- Grabación de origen de la voz Ponomarenko (Afanásiev, cuentos rusos): https://librivox.org/russian-fairy-tales-3-by-alexander-nikolayevich-afanasyev/
- Grabación de origen de la voz Solokha (Danilevski, «Степные сказки»): https://librivox.org/stepnyia-skazki-by-grigory-danilevsky/
- Grabación de origen de la voz Xenium (Pushkin, «Повести Белкина»): https://librivox.org/belkin-tales-by-alexander-pushkin/
