# bayt-me/remed-models

## Resumen

REMED Edge AI Models es un repositorio de modelos de lenguaje empaquetados para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. Lo publica el desarrollador bayt-me como parte de REMED, una aplicación de recordatorio de medicación y seguimiento de salud con enfoque offline-first. El repositorio no entrena modelos propios: redistribuye dos modelos de la familia Gemma de Google DeepMind (Gemma 3 1B IT y Gemma 4 E2B IT) ya cuantizados y convertidos al formato `.litertlm`.

La relevancia de este repositorio es práctica más que arquitectónica: ofrece artefactos listos para desplegar en dispositivos con recursos limitados, con cuantización INT4 (y un esquema híbrido 2/4/8 bits en el caso de Gemma 4 E2B), checksums SHA-256 publicados y una separación explícita de licencias entre ambos modelos. El tamaño de los artefactos va de unos 557 MiB (Gemma 3 1B) a unos 2,41 GiB (Gemma 4 E2B), lo que permite inferencia totalmente offline en hardware móvil o embebido.

El ámbito declarado es acotado: análisis en lenguaje natural de horarios de medicación, consultas sobre recordatorios y comandos generales de la aplicación. El autor excluye explícitamente cualquier uso clínico, diagnóstico, cálculo de dosis o triaje. Los modelos solo declaran soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma (transformer decoder-only); detalles exactos de Gemma 3 1B y Gemma 4 E2B no disponibles en la informacion proporcionada |
| Parametros totales | Gemma 3 1B IT: 1B (aproximado segun denominacion); Gemma 4 E2B IT: no disponible |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Gemma 3 1B: INT4. Gemma 4 E2B: esquema movil hibrido con pesos mixtos de 2, 4 y 8 bits y embeddings mapeados en memoria |
| Idiomas soportados | Ingles (en) |
| Licencia | Multi-licencia: Gemma 4 E2B bajo Apache 2.0; Gemma 3 1B bajo Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | LiteRT-LM (`.litertlm`), con ficheros `.sha256` de verificacion |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos; ambos proceden de Google DeepMind y se redistribuyen desde los repositorios `litert-community/Gemma3-1B-IT` y `litert-community/gemma-4-E2B-it-litert-lm`. La contribución de bayt-me es el empaquetado: conversión al formato LiteRT-LM, cuantización y publicación de checksums. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica reseñable está en el esquema de cuantización de Gemma 4 E2B: pesos mixtos de 2, 4 y 8 bits combinados con embeddings mapeados en memoria, lo que reduce la huella en RAM durante la carga y permite ejecutar el modelo en dispositivos móviles. Gemma 3 1B usa una cuantización INT4 convencional. El runtime LiteRT-LM (antes parte del ecosistema LiteRT/TFLite de Google) está optimizado para aceleración en CPU, GPU y NPU de dispositivos, y el formato `.litertlm` incluye el grafo y los pesos empaquetados para ese runtime. No se dispone de detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones internas de los modelos base.

## Capacidades

- Generación de texto conversacional e instrucciones (ambos modelos son variantes IT, instruction-tuned).
- Análisis en lenguaje natural de horarios y pautas de medicación, según el caso de uso declarado por el autor.
- Respuesta a consultas sobre recordatorios y comandos de la aplicación REMED.
- Razonamiento en dispositivo y asistencia conversacional de alta eficiencia (rol declarado para Gemma 4 E2B).
- Seguimiento de instrucciones en dispositivos con memoria muy limitada (rol declarado para Gemma 3 1B).
- Ejecución totalmente offline, sin dependencia de red.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Modo de razonamiento extendido o etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés.

## Casos de uso

- Recordatorios de medicación en lenguaje natural: el usuario puede escribir "recuérdame la pastilla de la tensión cada mañana a las 8" y el modelo interpreta la pauta y la convierte en una estructura de recordatorio. Adecuado porque el modelo corre offline en el propio dispositivo, sin enviar datos de salud a un servidor.
- Consultas sobre la agenda de medicación: el usuario pregunta "¿qué me toca tomar después de comer?" y el modelo responde a partir del contexto de la aplicación. La ventana de contexto exacta no está disponible, pero el caso de uso es de conversaciones cortas.
- Comandos de la aplicación: navegación por menús, activación de funciones o ajustes mediante lenguaje natural, reduciendo la fricción para usuarios con poca familiaridad tecnológica.
- Aplicaciones de salud offline-first en zonas sin conectividad: el despliegue en LiteRT-LM permite funcionar en dispositivos sin red, algo relevante en entornos rurales o con conectividad intermitente.
- Prototipado de asistentes embebidos: el artefacto `.litertlm` con checksum publicado sirve como base para experimentar con inferencia en Android, iOS o hardware embebido compatible con LiteRT.
- Verificación de integridad en pipelines de distribución: los ficheros `.sha256` permiten validar los artefactos en procesos de empaquetado y despliegue de aplicaciones móviles.
- Asistencia conversacional general de bajo consumo en dispositivos: Gemma 4 E2B puede usarse para diálogo y razonamiento ligero en hardware móvil gracias a su cuantización híbrida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Gemma 3 1B IT INT4 ocupa unos 557 MiB en disco; Gemma 4 E2B IT ocupa unos 2,41 GiB. La RAM necesaria en ejecución es algo superior al tamaño del artefacto por el estado del runtime y el contexto, pero no se publican cifras exactas.
- GPU recomendadas: no disponibles. El runtime LiteRT-LM está orientado a aceleración en dispositivos (CPU, GPU móvil, NPU), no a GPUs de servidor como A100 o H100.
- GPU de consumo: el objetivo declarado es hardware móvil y embebido; no se documenta compatibilidad con RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: runtime LiteRT-LM (formato `.litertlm`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REMED Gemma 3 1B IT (este repo) | ~1B | No disponible | INT4 | Gemma Terms of Use | LiteRT-LM, 557 MiB |
| REMED Gemma 4 E2B IT (este repo) | No disponible | No disponible | Hibrida 2/4/8 bits | Apache 2.0 | LiteRT-LM, 2,41 GiB |
| `litert-community/Gemma3-1B-IT` | ~1B | No disponible | Varias | Gemma Terms of Use | LiteRT / LiteRT-LM |
| `google/gemma-4-E2B-it` | No disponible | No disponible | Original (sin cuantizar) | Apache 2.0 | Pesos originales |

La comparativa con modelos de otros ecosistemas (por ejemplo, alternativas de 1-2B para on-device de otros fabricantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No son dispositivos médicos: el autor prohíbe explícitamente su uso para diagnóstico, decisiones de tratamiento, generación de recetas, cálculo de dosis, triaje o respuesta a emergencias.
- Las salidas pueden ser incompletas o incorrectas y nunca deben tomarse como consejo médico profesional.
- Solo soportan inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación inherente a modelos de 1-2B parámetros, especialmente en el dominio de salud.
- Licencias distintas por modelo: Gemma 3 1B está sujeto a Gemma Terms of Use y a la Prohibited Use Policy, con restricciones que deben revisarse antes de uso comercial; Gemma 4 E2B es Apache 2.0.
- El repositorio no está afiliado ni respaldado por Google; Gemma es marca de Google LLC.
- Formato propietario del runtime (`.litertlm`): el modelo no es directamente utilizable en stacks estándar como transformers, vLLM o llama.cpp.
- No se documentan sesgos específicos, longitud de contexto ni comportamiento en conversaciones largas.
- La fecha de creación del repositorio (2026-11-19) y los tags que mencionan Gemma 4 deben tratarse con cautela: verificar la procedencia y los checksums antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bayt-me/remed-models
- Gemma 3 1B IT (LiteRT community): https://huggingface.co/litert-community/Gemma3-1B-IT
- Gemma 4 E2B IT (LiteRT community): https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Gemma 4 E2B IT (Google): https://huggingface.co/google/gemma-4-E2B-it
- Gemma 3 1B IT (Google): https://huggingface.co/google/gemma-3-1b-it
- Despliegue LiteRT: https://gemma.ai/deployment/litert/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
