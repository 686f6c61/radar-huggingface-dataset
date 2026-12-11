# cpral/MikolAI-Tyci-Tyci-4.53M-0.2-Polish-PL-TTS

## Resumen

MikołAI Tyci Tyci 4.53M 0.2 es un sintetizador de voz (text-to-speech) en polaco desarrollado por el usuario cpral. Se trata de un modelo extremadamente compacto, con tan solo 4,533 millones de parámetros en la red utilizada durante la síntesis, lo que lo sitúa en la categoría de modelos "tiny". Genera audio mono a 24 kHz con una única voz masculina.

El modelo emplea la arquitectura tiny-voca, y su código de entrenamiento es un fork del proyecto `slyszeglosy`. Está diseñado exclusivamente para la síntesis de habla en polaco y se distribuye bajo la licencia OpenMDW 1.1. Su reducido tamaño lo hace especialmente atractivo para despliegues en entornos con recursos limitados, como CPU o GPUs de gama baja.

La relevancia de este modelo radica en su eficiencia: con apenas 4,53 millones de parámetros es capaz de generar habla inteligible en polaco, lo que permite su ejecución en hardware muy modesto. Fue entrenado sobre 1500 horas de habla sintética polaca generada por VoxCPM2, lo que plantea consideraciones importantes sobre la naturalidad y diversidad del habla resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca |
| Parametros totales | 4,533 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | inference.pt (PyTorch), config.json |
| Frecuencia de muestreo | 24 kHz, mono |
| Voces | una voz masculina |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura tiny-voca, una red neuronal compacta orientada a la síntesis de voz. El código de entrenamiento es un fork del proyecto `slyszeglosy`. La red empleada durante la síntesis cuenta con 4,533 millones de parámetros, lo que la convierte en un modelo muy ligero en comparación con los sistemas TTS convencionales.

El entrenamiento se realizó sobre habla sintética polaca generada por VoxCPM2. Los primeros 100.000 pasos se ejecutaron sobre 206 horas de grabaciones; posteriormente el entrenamiento continuó sobre el conjunto completo de 1500 horas hasta el paso 200.000, con una tasa de aprendizaje constante de 0,0003 y un coeficiente GAN de 6. El entrenamiento se llevó a cabo en un equipo local con 8 GPUs 3090 Ti. Entre los pasos 22.000 y 40.000, la mitad de las locuciones utilizaron prosodia grabada; desde el paso 60.000 el coeficiente de gradiente adversarial se fijó en 6; y desde el paso 76.000 el presupuesto de GPU fue de 4500 frames y un máximo de 16 locuciones con LR constante de 0,0003.

## Capacidades

- Síntesis de voz (text-to-speech) en polaco con una única voz masculina.
- Generación de audio mono a 24 kHz.
- Soporte de control mediante semilla (`seed`) para reproducibilidad en la generación.
- Función `match_frontend` para el emparejamiento del frontend de texto.
- Capacidad de generar locuciones largas (se incluyen ejemplos de narraciones extensas en la model card).
- No soporta tool calling ni function calling (no aplica a un modelo TTS).
- No dispone de modo de razonamiento ni capacidades de agente.
- Capacidad multilingüe limitada exclusivamente al polaco.

## Casos de uso

- **Lectura de textos en polaco**: el modelo puede sintetizar artículos, noticias o documentos en polaco, adecuado por su bajo coste computacional y su capacidad de generar locuciones largas, como demuestran los ejemplos de narraciones incluidas en la model card.
- **Sistemas de accesibilidad**: integración en lectores de pantalla o aplicaciones de asistencia para personas con discapacidad visual que necesiten una voz en polaco, ejecutable en CPU gracias a su reducido tamaño.
- **Asistentes de voz embebidos**: despliegue en dispositivos con recursos limitados (Raspberry Pi, sistemas empotrados) para dar respuestas habladas en polaco, ya que el modelo cabe en menos de 0,3 GB.
- **Generación de audiolibros o pódcast**: síntesis de narraciones largas en polaco, aprovechando la capacidad demostrada con textos extensos de Wattpad incluidos como ejemplos.
- **Pruebas y prototipado de pipelines TTS**: por su licencia permisiva y su simplicidad de instalación vía pip, sirve como base para experimentar con síntesis de voz en polaco antes de escalar a modelos mayores.
- **Avisos automatizados y sistemas de megafonía**: generación de mensajes hablados pregrabados o dinámicos en polaco (por ejemplo, anuncios en comercios o transporte), donde la latencia y el coste son críticos.
- **Investigación en TTS de bajo recursos**: como modelo de referencia para estudiar el rendimiento de arquitecturas tiny en síntesis de voz, dado su tamaño y su documentación de entrenamiento detallada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 4,53 millones de parámetros, la inferencia requiere muy poca memoria; el repositorio completo ocupa 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- **GPU recomendadas**: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el autor entrenó con 8x RTX 3090 Ti, pero la inferencia puede ejecutarse en GPUs mucho menores (GTX 1050, RTX 2060, etc.) o en CPU.
- **¿Cabe en GPU consumer?**: sí, en prácticamente cualquier GPU consumer e incluso en CPU (el ejemplo de la model card usa `device="cpu"`).
- **Opciones de despliegue**: el modelo se distribuye como `inference.pt` (PyTorch) y se carga mediante la librería `tiny_voca` (instalable desde el repositorio de GitHub del autor). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo TTS de este tipo.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni comparaciones con otros modelos TTS en la información disponible, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- **Entrenamiento sobre voz sintética**: el modelo se entrenó exclusivamente sobre habla generada por VoxCPM2, lo que puede introducir artefactos o limitar la naturalidad y diversidad prosódica respecto a modelos entrenados con voz humana real.
- **Una única voz**: solo dispone de una voz masculina, sin posibilidad de seleccionar otras voces o estilos.
- **Idioma único**: únicamente soporta polaco; no es multilingüe.
- **Riesgo de alucinación acústica**: como todo modelo generativo, puede producir pronunciaciones incorrectas, artefactos o entonaciones extrañas en textos fuera de distribución.
- **Licencia OpenMDW 1.1**: es necesario revisar los términos de esta licencia para confirmar las condiciones de uso comercial, ya que no es una licencia tan extendida como Apache 2.0 o MIT.
- **Madurez del proyecto**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y depende de una librería (`tiny_voca`) instalable desde un repositorio de GitHub, lo que implica menor soporte y mantenimiento que alternativas consolidadas.
- **Sin benchmarks publicados**: no hay métricas objetivas de calidad (MOS, WER, etc.) que permitan evaluar su rendimiento frente a otros sistemas.
- **Contexto y longitud de entrada**: no se especifica la longitud máxima de texto que el modelo puede sintetizar de una vez; las locuciones largas pueden requerir segmentación manual.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.2-Polish-PL-TTS)
- [Arquitectura tiny-voca (GitHub)](https://github.com/n4ze3m/tiny-voca)
- [Proyecto slyszeglosy (GitHub)](https://github.com/damaon/slyszeglosy)
- [Repositorio de instalación mikolai-tts-tyci (GitHub)](https://github.com/adamo1139/mikolai-tts-tyci)
