# Franz1962/SIVA-Offline-MT

## Resumen
SIVA-Offline-MT es un archivo de modelo de traducción automática distribuido por el usuario independiente Franz1962 en Hugging Face, presentado como espejo sin modificaciones del modelo VoxNexus-MT-0.6B-GGUF. Está empaquetado en formato GGUF y cuenta con 630.868.608 parámetros según los metadatos del Hub, lo que lo sitúa en la gama de 0,6B. Su propósito declarado es servir de motor de traducción local y sin conexión para la aplicación independiente SIVA para Android.

El modelo se publica bajo la licencia VoxNexus MT Community 1.0, que incluye términos de GEMMA y requisitos de registro y de ingresos anuales para uso comercial. Esta ficha describe el artefacto tal como se publica en el Hub; los detalles de arquitectura interna, datos de entrenamiento y evaluación no están documentados en la información disponible.

La relevancia actual radica en la posibilidad de desplegar traducción automática totalmente offline en dispositivos y en entornos sin conectividad, con un tamaño de repositorio de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 630.868.608 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato GGUF; se desconocen los niveles concretos publicados) |
| Idiomas soportados | no disponible |
| Licencia | voxnexus-mt-community-1.0 (términos de GEMMA incluidos) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. El modelo original (VoxNexus-MT-0.6B-GGUF) no detalla en la información proporcionada si emplea un transformer encoder-decoder, decoder-only u otra topología, ni el número de capas, cabezas o dimensión del modelo.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del corpus, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones concretas como decodificación especulativa. El artefacto publicado por Franz1962 se describe como una distribución sin modificar del modelo original de VoxNexus, por lo que las características de entrenamiento corresponden a ese modelo origen y no están documentadas aquí.

## Capacidades
- Traducción automática: es la tarea declarada en el pipeline del Hub (`translation`).
- Ejecución local y offline: el formato GGUF permite la ejecución en dispositivos sin conexión a red.
- Integración en aplicaciones Android: diseñado como motor de la aplicación independiente SIVA.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con la infraestructura de inferencia de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se especifican los idiomas admitidos ni la dirección de traducción.

## Casos de uso
- Traducción en la aplicación SIVA para Android: el modelo se distribuye específicamente como motor offline para esta app, de modo que los usuarios pueden traducir texto sin conexión y sin enviar datos a servidores externos.
- Traducción en entornos con conectividad limitada: al ejecutarse localmente en formato GGUF, puede desplegarse en dispositivos de campo, zonas rurales o sistemas embarcados donde no hay acceso a la red.
- Traducción de contenido sensible con privacidad: al procesarse todo en local, es adecuado para traducir documentos que no deben salir del dispositivo, como comunicaciones sanitarias o legales.
- Asistencia a la comunicación en viajes: integrado en una app móvil, permite consultar traducciones de texto sin depender de cobertura de datos.
- Procesamiento por lotes en local: con un tamaño de 0,4 GB y 630 millones de parámetros, puede ejecutarse mediante llama.cpp u otro runtime GGUF en un equipo de sobremesa para traducir archivos de texto de forma repetida y sin coste por token.
- Prototipado y pruebas de pipelines de traducción: utilizable como motor de referencia en entornos de desarrollo para comparar con modelos de mayor tamaño antes de elegir una solución de producción.
- Atención al cliente multilingüe en instalaciones aisladas: en puntos de atención sin acceso externo, puede incorporarse a una interfaz que traduzca mensajes escritos en tiempo real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 630.868.608 parámetros y cuantización en 4 bits el peso ronda los 0,3-0,4 GB; en 8 bits, alrededor de 0,6-0,7 GB; en 16 bits, aproximadamente 1,2-1,3 GB. Se trata de estimaciones a partir del número de parámetros, no de datos publicados.
- GPU recomendadas: por el tamaño, no requiere GPU dedicada de gama alta; puede ejecutarse en CPU y en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 con holgura.
- Cabida en GPU de consumo: sí, el modelo cabe con facilidad en cualquier GPU de consumo actual y también en dispositivos móviles con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, runtime GGUF genérico y, por la etiqueta `endpoints_compatible`, la infraestructura de inferencia de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de información suficiente sobre el modelo original ni sobre alternativas comparables en la documentación proporcionada para elaborar una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SIVA-Offline-MT | 630.868.608 | no disponible | voxnexus-mt-community-1.0 | GGUF en Hugging Face |
| VoxNexus-MT-0.6B-GGUF (original) | no disponible | no disponible | voxnexus-mt-community-1.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia restrictiva: la licencia VoxNexus MT Community 1.0 exige registro y establece un requisito de ingresos anuales de 1.000.000 USD para usuarios comerciales; el uso comercial sin cumplir estos requisitos no está permitido.
- Términos de GEMMA: el modelo está sujeto a los términos de GEMMA incluidos en el repositorio.
- Espejo no oficial: el autor declara que este espejo independiente no está respaldado por VoxNexus ni por Google, por lo que no hay garantía de soporte ni de actualizaciones.
- Idiomas y dirección de traducción no documentados: no se especifican los pares de idiomas disponibles, lo que impide evaluar su cobertura antes de integrarlo.
- Arquitectura y entrenamiento desconocidos: no hay información sobre el contexto máximo, el corpus de entrenamiento ni el rendimiento medido.
- Riesgo de alucinación y errores de traducción: al no haber benchmarks publicados, no se conoce la calidad de las traducciones ni su comportamiento en dominios especializados.
- Sin mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de actualización es próxima a la de creación.
- Sesgos: no disponible; no se ha documentado ningún análisis de sesgos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Franz1962/SIVA-Offline-MT
- Modelo original: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B-GGUF
- Registro de licencia comunitaria: https://voxnexus.ai/community-license/register
