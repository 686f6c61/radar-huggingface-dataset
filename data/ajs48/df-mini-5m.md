# AJS48/DF-mini-5M

## Resumen

DF-mini-5M es un modelo de decisión ultracompacto de 4,9 millones de parámetros desarrollado por AJS48, orientado a la clasificación de intenciones y la ejecución de comandos de PC escritos o hablados. Resuelve un problema muy acotado: mapear una frase corta del usuario (por ejemplo, "abre la calculadora" o "sube el volumen") a una de las 41 acciones predefinidas del sistema, sin necesidad de un LLM generativo de gran tamaño. Es relevante porque demuestra que una tarea de control de escritorio puede resolverse en local con un modelo de menos de 5 MB y latencias de milisegundos, lo que permite distribuirlo junto a una aplicación de escritorio sin dependencias de nube.

El modelo se publica en formato safetensors bajo licencia Apache 2.0, con un repositorio de tamaño prácticamente nulo (0,0 GB), y viene acompañado de una mini barra personalizada que lo ejecuta en Windows mediante un script `.bat`. El autor reporta tiempos de respuesta de entre 3 y 5 milisegundos, con una primera inferencia que puede tardar hasta siete segundos. No hay información pública sobre arquitectura interna, datos de entrenamiento ni benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.897.836 (~4,9 M) |
| Parámetros activos | no es MoE (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de intenciones / modelo de decisión |
| Número de acciones | 41 |
| Latencia reportada | 3-5 ms (hasta 7 s en el primer prompt) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: no se especifica si se trata de un transformer pequeño, una red recurrente o un clasificador más sencillo. Lo único confirmado es que se distribuye en safetensors con 4.897.836 parámetros de pesos totales y que el pipeline declarado es "decision-model" con la etiqueta "intent-classification", es decir, un modelo que produce una etiqueta de acción a partir de una entrada de texto.

En cuanto al entrenamiento, el autor indica que se entrenó exclusivamente con comandos en inglés y que las métricas publicadas provienen de comandos generados con plantillas del mismo tipo que las usadas durante el entrenamiento, manteniendo nombres fuera del conjunto de entrenamiento. No se han publicado detalles sobre número de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO, etc.) ni innovaciones técnicas concretas. El autor advierte explícitamente de que, al proceder de plantillas similares a las de entrenamiento, la precisión sobre habla real será inferior a la reportada.

## Capacidades

- Clasificación de intenciones en inglés para 41 acciones: `none`, `open_app`, `close_app`, `play_music`, `pause`, `next_track`, `previous_track`, `volume_up`, `volume_down`, `mute`, `type_text`, `search_web`, `screenshot`, `click`, `double_click`, `right_click`, `scroll_up`, `scroll_down`, `open_browser`, `open_calculator`, `open_notes`, `open_files`, `open_settings`, `lock_pc`, `show_desktop`, `minimize`, `maximize`, `switch_app`, `new_tab`, `close_tab`, `go_back`, `refresh`, `copy`, `paste`, `undo`, `save`, `select_all`, `press_enter`, `zoom_in`, `zoom_out`, `tell_time`, `set_timer`.
- Soporte de entrada de texto escrito y de entrada de voz (el paquete incluye integración con un modelo de reconocimiento de voz que se descarga en el primer uso).
- No se reporta soporte de tool calling, function calling, razonamiento multi-paso, generación de texto libre, código, matemáticas, visión ni audio más allá del reconocimiento de voz del paquete de escritorio.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Automatización de escritorio en Windows: la mini barra incluida en el paquete intercepta la entrada del usuario y llama al modelo para decidir y ejecutar acciones como abrir aplicaciones, controlar la reproducción multimedia o ajustar el volumen. Es adecuado porque la latencia de 3-5 ms permite una respuesta casi instantánea sin salir del equipo.
- Dictado y accesibilidad: usuarios con movilidad reducida pueden controlar el escritorio mediante comandos de voz, ya que la integración con reconocimiento de voz se activa con F8 o con el botón de micrófono.
- Ejecución de comandos en entornos sin conectividad: al ser un modelo de menos de 5 MB en safetensors, cabe en cualquier máquina y no requiere llamadas a servicios externos, por lo que funciona en equipos aislados o con requisitos de privacidad.
- Prototipado de asistentes por voz de dominio cerrado: sirve como base para pipelines donde el vocabulario de acciones esté acotado y las plantillas de entrada se conozcan de antemano, gracias a las métricas de 99,7 % (ortografía correcta) y 99,2 % (con errores) sobre el conjunto de test del autor.
- Integración en aplicaciones de escritorio de terceros: el modelo se puede descargar con `hf download AJS48/DF-mini-5M --local-dir DF-mini` y empaquetar con el script `.bat` o consumirse directamente desde safetensors en un runtime propio.
- Educación y experimentación en clasificación de intenciones: su tamaño reducido y su licencia Apache 2.0 permiten usarlo como ejemplo didáctico de modelos de decisión para control de interfaz.

## Benchmarks y rendimiento

El autor publica únicamente métricas propias sobre comandos generados con plantillas similares a las de entrenamiento (nombres fuera del conjunto de entrenamiento):

| Métrica | Resultado |
|---|---|
| Acción y palabras correctas, ortografía correcta | 99,7 % |
| Acción y palabras correctas, con errores ortográficos | 99,2 % |
| Latencia por inferencia | 3-5 ms |
| Latencia de la primera inferencia | hasta 7 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 100 MB para el modelo en sí (4,9 M de parámetros en safetensors, ~20 MB en fp32). El paquete de escritorio consume recursos adicionales por la mini barra y, opcionalmente, por el modelo de reconocimiento de voz que se descarga en el primer uso.
- GPU recomendadas: no aplica; el modelo está pensado para ejecutarse en CPU en equipos de escritorio convencionales. Cualquier GPU comercial (RTX 4090, A100, H100) lo ejecuta sin dificultad, aunque no es necesario.
- Cabe en cualquier GPU de consumo y en CPU; el límite real lo marca el sistema operativo (paquete orientado a Windows con script `.bat`).
- Opciones de despliegue: el autor proporciona una mini barra con instalación mediante `hf download` y ejecución con `DF-mini.bat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 3-5 ms por prompt y hasta 7 s en el primer prompt, según el autor. No se proporcionan datos de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores de intención para control de escritorio con menos de 10 M de parámetros) en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DF-mini-5M | 4,9 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Base de evaluación limitada: las métricas de 99,7 % y 99,2 % proceden de plantillas del mismo tipo que las usadas en entrenamiento, por lo que el autor advierte de que la precisión sobre habla real será menor.
- Solo inglés: no hay soporte para comandos en castellano ni en otros idiomas.
- Dominio muy cerrado: únicamente devuelve una de las 41 acciones listadas; cualquier petición fuera de ese conjunto se resolverá probablemente como `none` o con una acción incorrecta.
- Sin documentación técnica: no se detalla arquitectura, datos de entrenamiento ni método de cuantización, lo que dificulta evaluar el comportamiento fuera de los casos previstos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar la licencia del modelo de reconocimiento de voz que se descarga en el primer uso, ya que no se detalla en la model card.
- Paquete orientado a Windows: la integración con la mini barra depende de un script `.bat` y de un sistema Windows; no se documenta soporte para Linux o macOS.
- Repositorio con 0 descargas: no hay evidencia pública de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AJS48/DF-mini-5M
- Repositorio de descarga sugerido en la model card: `hf download AJS48/DF-mini-5M --local-dir DF-mini`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
