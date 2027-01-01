# metalteca-tech/pocket-tts-without-voice-cloning

## Resumen

Pocket TTS es un modelo de síntesis de voz (text-to-speech) ligero desarrollado por Kyutai, distribuido en el repositorio `metalteca-tech/pocket-tts-without-voice-cloning`, una variante que, por su nombre, elimina la capacidad de clonación de voz. Con aproximadamente 100 millones de parámetros, está diseñado para ejecutarse de forma eficiente en CPU sin necesidad de GPU ni de APIs externas, lo que reduce la infraestructura necesaria para integrar TTS en aplicaciones.

El modelo soporta seis idiomas (inglés, francés, alemán, portugués, italiano y español), genera audio en streaming con una latencia de unos 200 ms hasta el primer fragmento y alcanza velocidades superiores al tiempo real (aproximadamente 6x en una CPU de MacBook Air M4 usando solo dos núcleos). Puede procesar textos de longitud arbitraria y ofrece API de Python, CLI y ejecución en el navegador.

Su relevancia actual radica en que permite desplegar TTS de calidad en entornos con recursos limitados, sin depender de servicios en la nube, y con una licencia CC-BY-4.0 que facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; detalles en el paper arXiv:2509.06926) |
| Parametros totales | ~100M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta entradas de texto de longitud ilimitada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés, francés, alemán, portugués, italiano, español |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo, aunque se trata de un sistema de síntesis de voz neuronal con unos 100M de parámetros. La documentación menciona variantes de 24 capas para idiomas distintos del inglés, descritas como de mayor calidad pero más lentas, lo que sugiere una arquitectura basada en capas apiladas cuya profundidad afecta a la calidad y al coste computacional.

El repositorio incluye código de entrenamiento (publicado en agosto de 2026 según la model card), lo que permite entrenar modelos propios. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El paper asociado es arXiv:2509.06926 y el informe técnico está disponible en el blog de Kyutai.

## Capacidades

- Síntesis de voz a partir de texto con salida en streaming.
- Baja latencia: aproximadamente 200 ms hasta el primer fragmento de audio.
- Velocidad superior al tiempo real (~6x en CPU de MacBook Air M4 con 2 núcleos).
- Procesamiento de textos de longitud ilimitada.
- Soporte multilingüe: inglés, francés, alemán, portugués, italiano y español.
- API de Python y CLI (`pocket-tts generate`, `pocket-tts serve`, `pocket-tts export-voice`).
- Ejecución en el navegador (implementaciones in-browser).
- Catálogo de voces preentrenadas con licencias individuales documentadas.
- Selección de variantes de mayor calidad (24 capas) para idiomas distintos del inglés.
- Clonación de voz: la model card original la menciona, pero esta variante del repositorio se denomina "without-voice-cloning", por lo que se asume deshabilitada o eliminada (no confirmado en la información disponible).

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo puede sintetizar textos largos sin límite de longitud y ejecutarse en CPU, lo que permite integrarlo en lectores de pantalla o aplicaciones de lectura sin infraestructura GPU.
- Asistentes de voz en dispositivos de borde: con ~100M de parámetros y ejecución en dos núcleos de CPU, es viable en Raspberry Pi, portátiles modestos o navegadores, ofreciendo respuestas habladas con latencia de ~200 ms.
- Generación de audio para contenido educativo multilingüe: el soporte de seis idiomas permite producir narraciones en inglés, francés, alemán, portugués, italiano y español desde un único pipeline.
- Integración en chatbots y agentes conversacionales: la API de Python y el modo servidor (`serve`) facilitan conectar el TTS con pipelines de LLM para respuestas habladas en tiempo real.
- Audiolibros y boletines informativos automatizados: la capacidad de procesar texto ilimitado y las velocidades superiores al tiempo real permiten generar horas de audio en minutos sobre CPU.
- Prototipado y demos en navegador: las implementaciones in-browser permiten ofrecer síntesis de voz en aplicaciones web sin backend, útil para demos, juegos o herramientas interactivas.
- Localización de contenidos de vídeo y podcasts: generación de pistas de voz en varios idiomas con voces preentrenadas y licencias documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son operativos: ~200 ms de latencia hasta el primer fragmento de audio y ~6x tiempo real en una CPU de MacBook Air M4 usando 2 núcleos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecución en CPU con PyTorch 2.5+ (versión CPU).
- GPU recomendadas: no aplica; el modelo está optimizado para CPU.
- Consumer GPU: no es necesario; funciona en CPU de portátiles (probado en MacBook Air M4) y potencialmente en navegador.
- CPU: se menciona el uso de solo 2 núcleos de CPU.
- Opciones de despliegue: paquete `pocket-tts` vía pip/uv, CLI (`generate`, `serve`, `export-voice`), API de Python, implementaciones en navegador, y configuración mediante YAML local, URL `https://` o rutas `hf://`.
- Latencia y throughput: ~200 ms hasta el primer chunk de audio; ~6x tiempo real en MacBook Air M4.
- Compatibilidad: Python 3.10, 3.11, 3.12, 3.13 y 3.14; PyTorch 2.5+.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables (como otros TTS ligeros tipo Piper, Kokoro o Coqui XTTS), por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Idiomas | Ejecucion | Licencia |
|---|---|---|---|---|
| Pocket TTS (esta variante) | ~100M | 6 | CPU, navegador | CC-BY-4.0 |
| Alternativas (Piper, Kokoro, XTTS) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante del repositorio indica "without-voice-cloning": no se debe asumir capacidad de clonación de voz, a pesar de que la model card original la mencione.
- La model card original prohíbe explícitamente la suplantación de voz o clonación sin consentimiento explícito y legal, la desinformación y la generación de contenido ilícito, difamatorio o invasivo de la privacidad.
- Existe un formulario de acceso restringido (`extra_gated_prompt`/`extra_gated_fields`) en la model card original que condiciona el uso.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2027-01-01: es una réplica reciente de terceros, no el repositorio oficial de Kyutai, por lo que conviene verificar la integridad de los pesos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; las voces individuales tienen licencias propias documentadas en `kyutai/tts-voices`.
- No hay datos publicados de benchmarks ni de calidad subjetiva (MOS) en la información disponible.
- La calidad puede variar entre idiomas y entre las variantes de 12 y 24 capas.
- Posibles sesgos derivados de los datasets de voz utilizados (no detallados en la información disponible).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/metalteca-tech/pocket-tts-without-voice-cloning
- Modelo original: https://huggingface.co/kyutai/pocket-tts
- Catálogo de voces y licencias: https://huggingface.co/kyutai/tts-voices
- Demo: https://kyutai.org/pocket-tts
- Repositorio GitHub: https://github.com/kyutai-labs/pocket-tts
- Código de entrenamiento: https://github.com/kyutai-labs/pocket-tts/blob/main/training/README.md
- Informe técnico: https://kyutai.org/blog/2026-01-13-pocket-tts
- Paper: https://arxiv.org/abs/2509.06926
- Documentación: https://kyutai-labs.github.io/pocket-tts/
