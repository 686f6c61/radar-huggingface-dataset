# loom-ai-org/chatterbox-loom

## Resumen

Chatterbox-loom es un empaquetado del modelo text-to-speech Chatterbox (variante inglesa) de Resemble AI, exportado al formato GGUF propio del motor loom.cpp. El autor del repositorio es loom-ai-org, responsable también del runtime loom-py (paquete `loom-py-rt` en PyPI) y de las herramientas loom-exporter. El modelo resuelve la síntesis de voz a partir de texto en inglés con una voz incorporada en el propio checkpoint, sin necesidad de fonemizador externo.

Técnicamente se trata de un modelo híbrido: un modelo de tokens tipo Llama que codifica el texto y genera tokens de habla, seguido de un decodificador de flow-matching que produce la forma de onda. El checkpoint exportado contiene 670.385.129 parámetros y se distribuye como un único fichero GGUF autocontenido que incluye las topologías de grafo, el tokenizador (si lo hay) y el script controlador. El repositorio ocupa 10,7 GB y la licencia es MIT, heredada del modelo base.

Su relevancia radica en que traslada un TTS neuronal de calidad a inferencia local y dispositivos pequeños mediante un formato de pesos único y un runtime ligero, a costa de eliminar funciones del paquete original como la marca de agua Perth o la clonación de voz. Está orientado exclusivamente a inglés y comparte pesos sin modificar con ResembleAI/chatterbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: modelo de tokens tipo Llama (texto a tokens de habla) + decodificador de flow-matching (tokens a forma de onda) |
| Parametros totales | 670.385.129 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye un único GGUF sin detallar niveles de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (`chatterbox.gguf`), exportado con loom-exporter |
| Frecuencia de muestreo | 24000 Hz (valor que debe pasarse explícitamente) |
| Modelo base | ResembleAI/chatterbox |
| Librería de inferencia | loom-py-rt (runtime loom.cpp) |
| Tamaño del repositorio | 10,7 GB |

## Arquitectura y entrenamiento

El modelo combina dos etapas en un mismo fichero: un modelo de lenguaje autorregresivo de tipo Llama que convierte el texto de entrada en tokens de habla, y un decodificador de flow-matching que transforma esos tokens en la forma de onda final a 24 kHz. El texto se codifica internamente, por lo que no requiere fonemizador ni pipeline de preprocesado lingüístico externo. La exportación a GGUF conserva las topologías de grafo del modelo original, el tokenizador y un script controlador que documenta en su cabecera todos los argumentos aceptados.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al modelo base ResembleAI/chatterbox y no se detallan en la información proporcionada. La generación de tokens de habla es estocástica por defecto, con temperatura 0,8, min_p 0,05, penalización por repetición 1,2 y classifier-free guidance de 0,5; es posible fijar una semilla para reproducir una salida o usar temperatura 0 para una decodificación guiada determinista, verificada con una desviación de forma de onda de 2,5e-05 respecto a la referencia. El export admite streaming, con la señal troceada por el propio driver del modelo.

## Capacidades

- Síntesis de voz a partir de texto en inglés con una voz incorporada por defecto (`conds.pt`).
- Codificación de texto interna: no necesita fonemizador ni modelo auxiliar de pronunciación.
- Generación de audio por streaming, entregando la forma de onda por fragmentos cuya concatenación equivale exactamente a la salida de una inferencia completa (`stream.exact`).
- Control de reproducibilidad mediante semilla y modo determinista con temperatura 0.
- Paso de etiquetas de evento en el texto (por ejemplo `[laughter]` o `[sigh]`) tal como las procesa la referencia.
- Salida de audio a 24 kHz guardable en WAV.
- No soporta clonación de voz, tool calling, razonamiento multi-paso ni capacidades multimodales distintas del texto a voz.
- No incluye marca de agua neuronal.

## Casos de uso

- Narración local de documentos y artículos: el modelo sintetiza párrafos completos en inglés desde el propio texto, sin pipeline de fonemas, lo que simplifica la integración en lectores y aplicaciones de accesibilidad que corren en el dispositivo del usuario.
- Generación de locuciones para vídeo y pódcast: la salida a 24 kHz y el streaming permiten preescuchar fragmentos mientras se generan, útil para herramientas de edición que necesitan audio rápido sin depender de la nube.
- Asistentes de voz embebidos: al ser un GGUF único ejecutable con loom-py en dispositivos pequeños, encaja en prototipos de electrodomésticos, kioscos o terminales con recursos limitados que requieren TTS en local.
- Pruebas de integración continua de sistemas de voz: el modo determinista con temperatura 0 y la tolerancia de 2,5e-05 frente a la referencia permiten tests de regresión de audio reproducibles en pipelines automatizados.
- Investigación en TTS y evaluación de motores: al conservar los pesos sin modificar y documentar el driver embebido, sirve para comparar el comportamiento del runtime loom.cpp frente al paquete original de Resemble AI.
- Síntesis de avisos y notificaciones en aplicaciones en inglés: la voz única incorporada y la API de una sola llamada (`text2speech.infer`) reducen la complejidad de despliegue en servicios que solo necesitan una voz consistente.
- Demostraciones y prototipos de interfaces conversacionales: el streaming por fragmentos facilita la reproducción incremental en asistentes de escritorio o web sin esperar a la síntesis completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una verificación de fidelidad frente a la referencia: con decodificación guiada determinista, la forma de onda queda dentro de 2,5e-05 de la salida del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint tiene 670 millones de parámetros y el repositorio ocupa 10,7 GB, por lo que el peso en memoria depende del nivel de cuantización del GGUF, que no se detalla.
- GPU recomendadas: no disponible. El motor loom.cpp está orientado a inferencia local y dispositivos pequeños, según la propia model card.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el enfoque del export sugiere viabilidad en hardware modesto, pero no se especifican modelos concretos.
- Opciones de despliegue: runtime loom-py (`pip install -U "loom-py-rt[hub]>=1.0.0"`), con API `loom.Model.from_pretrained` y llamadas `text2speech.infer` y `text2speech.stream`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no aporta cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| chatterbox-loom | 670.385.129 | no disponible | en | MIT | GGUF (loom.cpp) | Export local sin marca de agua ni clonación de voz; voz única incorporada |
| ResembleAI/chatterbox | no disponible | no disponible | en (y variantes multilingües como modelos separados) | MIT | no disponible en la información | Modelo base original; incluye marca de agua Perth y clonación de voz en su paquete |
| Otros TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación directa con alternativas de la misma categoría no puede completarse con datos fiables a partir de la información disponible; la única referencia contrastable es el propio modelo base.

## Limitaciones y advertencias

- Sin marca de agua: el export excluye deliberadamente Perth, el sistema de marca de agua neuronal de Resemble AI, por lo que el audio generado no puede identificarse como sintético con su detector. Si se distribuye voz generada, hay que declararlo explícitamente.
- Una sola voz: la síntesis usa la voz por defecto del checkpoint (`conds.pt`). La clonación requiere el codificador de voz, el tokenizador de habla S3 y CAMPPlus, que este export no incluye.
- Generación estocástica por defecto: dos llamadas producen resultados distintos salvo que se fije `seed` o se use `temperature=0`.
- Solo inglés: los checkpoints multilingüe y Turbo son modelos distintos y no están incluidos en este fichero.
- Frecuencia de muestreo manual: si no se pasa `sample_rate=24000` y el GGUF no la declara, el audio se reproduce a velocidad incorrecta sin producir error.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo de síntesis de voz, los riesgos se refieren a pronunciación defectuosa o prosodia inadecuada más que a contenido factual.
- Licencia MIT: permite uso comercial, pero la ausencia de marca de agua traslada al usuario la responsabilidad legal y ética sobre el uso de la voz sintética.
- Madurez del ecosistema: el runtime loom-py y el formato loom.cpp son propios y poco extendidos (89 descargas, 0 likes en el momento de la consulta), lo que implica menor soporte comunitario y menor interoperabilidad con herramientas estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-ai-org/chatterbox-loom
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Runtime loom-py: https://github.com/loom-ai-org/loom-py
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
