# brevitech/neutts-mini-1-web

## Resumen
NeuTTS Mini 1 (copia no oficial para navegador, `brevitech/neutts-mini-1-web`) es un modelo de síntesis de voz (text-to-speech) derivado de `neuphonic/neutts-mini-1`, desarrollado originalmente por Neuphonic Limited. El repositorio redistribuye los pesos en formato GGUF sin modificar junto con las voces integradas del proyecto oficial y datos de pronunciación para chino, con el objetivo de facilitar su uso en entornos web y de navegador.

El modelo resuelve la generación de audio hablado a partir de texto en ocho idiomas (inglés, alemán, español, francés, italiano, portugués, coreano y chino) con un tamaño reducido de aproximadamente 37 millones de parámetros, lo que permite despliegues ligeros en cliente o en servidores modestos. Su relevancia actual radica en la combinación de un modelo compacto, licencia abierta con condiciones de ingresos y paquetes listos para consumo desde el navegador.

Esta ficha documenta exclusivamente la información disponible del repositorio y de la model card; no se dispone de detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 37.043.409 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivos `*.gguf`; niveles concretos no disponibles) |
| Idiomas soportados | en, de, es, fr, it, pt, ko, zh |
| Licencia | neutts-open-license-1.1 (licencia abierta de NeuTTS) |
| Formato de pesos | GGUF; incluye directorio `voices/` y `zh_g2p.bin.gz` |

## Arquitectura y entrenamiento
No se han publicado detalles de arquitectura en la información disponible. Se trata de un modelo de text-to-speech con 37.043.409 parámetros totales según los metadatos del Hub, y los archivos GGUF redistribuidos son idénticos a los del modelo base `neuphonic/neutts-mini-1`.

Tampoco se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas. El repositorio añade las voces integradas del proyecto oficial `github.com/neuphonic/neutts` sin cambios y recompone con gzip los datos de pronunciación para chino (`zh_g2p.bin.gz`) del mismo repositorio.

## Capacidades
- Síntesis de voz (text-to-speech) a partir de texto en ocho idiomas: inglés, alemán, español, francés, italiano, portugués, coreano y chino.
- Uso de voces integradas incluidas en el directorio `voices/` del repositorio.
- Soporte de pronunciación para chino mediante los datos G2P (`zh_g2p.bin.gz`).
- Ejecución en navegador mediante formato GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio de entrada o modo de pensamiento: no disponible.

## Casos de uso
- Lectura de artículos en navegador: el modelo puede integrarse en una aplicación web para leer en voz alta contenido textual en cualquiera de los ocho idiomas soportados, aprovechando los pesos GGUF para ejecución local en cliente.
- Asistentes de accesibilidad: permite convertir respuestas de interfaces web o aplicaciones en audio para usuarios con discapacidad visual, con despliegue ligero gracias a sus ~37 millones de parámetros.
- Narración de contenidos multilingües: puede generar locuciones en inglés, alemán, español, francés, italiano, portugués, coreano o chino para blogs, tutoriales o documentación.
- Avisos y notificaciones por voz: en aplicaciones web o paneles internos, el modelo puede sintetizar mensajes cortos en el navegador sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: permite añadir salida de voz a demos y pruebas de concepto con las voces integradas incluidas en `voices/`.
- Procesamiento de texto en chino con pronunciación específica: el paquete `zh_g2p.bin.gz` facilita la conversión de texto a fonemas para síntesis en chino.
- Generación de audio para contenidos educativos o de documentación técnica: útil para producir locuciones de apoyo en varios idiomas sin infraestructura pesada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 37.043.409 parámetros y pesos GGUF, el modelo es adecuado para entornos ligeros, pero no se especifican cifras por cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño reducido y el formato GGUF sugieren viabilidad en hardware modesto, aunque no se confirma en la documentación.
- Opciones de despliegue: ejecución en navegador mediante GGUF; no se indican integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa con alternativas de text-to-speech queda como no disponible.

## Limitaciones y advertencias
- Es una copia no oficial del modelo base `neuphonic/neutts-mini-1`; para usos distintos al navegador se recomienda acudir al repositorio original.
- Licencia `neutts-open-license-1.1`: el uso comercial está permitido solo si los ingresos anuales son inferiores a 1 millón de dólares estadounidenses; para otros casos debe usarse el modelo original bajo sus términos.
- Las voces integradas deben clonarse únicamente con el permiso del hablante, según la model card.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos del modelo.
- No se especifican limitaciones de contexto o de calidad por idioma.
- Los avisos de terceros están recogidos en `THIRD_PARTY_NOTICES.txt`.
- No se han publicado benchmarks ni métricas de calidad objetiva.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/brevitech/neutts-mini-1-web
- Modelo base original: https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio oficial de voces y datos G2P: https://github.com/neuphonic/neutts
- Licencia (archivo en el repositorio): LICENSE
- Avisos de terceros: THIRD_PARTY_NOTICES.txt
