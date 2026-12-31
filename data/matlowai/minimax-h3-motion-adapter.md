# MATLOWAI/MiniMax-H3-Motion-Adapter

## Resumen
MiniMax-H3-Motion-Adapter es un adaptador LoRA de rango 16 publicado por MATLOWAI sobre el modelo base MiniMaxAI/MiniMax-H3, orientado a la generación de vídeo a partir de imagen (image-to-video). No es un LoRA de movimiento genérico: su función concreta es mejorar el comportamiento del modelo durante la pasada de «de-rope» del nodo personalizado ComfyUI-MAINodes, que estira el reloj temporal de un fragmento para regenerar tramos de movimiento rápido sin que el resultado se acelere o invente movimiento de más.

El adaptador se entrenó durante unas pocas horas con 38 clips generados por el propio autor, y es una versión piloto. La relevancia práctica es acotada pero clara: en el ejemplo publicado de un combate animado, el LoRA reduce la alternancia por fotograma de 0,370 a 0,134 y aproxima la tasa de movimiento a la solicitada por el plano (de 1,416 a 1,011), a costa de un mayor tiempo de cómputo y de una pérdida de saturación en tonos cálidos.

Se distribuye en formato safetensors de 1,1 GB de repositorio, con licencia MIT, y requiere el flujo de trabajo específico de ComfyUI-MAINodes para funcionar: cargado en una generación texto-a-vídeo convencional solo aporta los costes sin ninguno de los beneficios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión MiniMax-H3; rango 16 |
| Parametros totales | No disponible (adaptador; el repo pesa 1,1 GB) |
| Parametros activos | No disponible (no es MoE el adaptador; se desconoce la arquitectura exacta de MiniMax-H3) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card menciona cuantización en las tarjetas de ajustes de las demos, sin detallar tipos |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`minimax_h3_motion_adapter_pilot_r16.safetensors`, nombre de entrenamiento `p4_pilot_k100.safetensors`) |

## Arquitectura y entrenamiento
El archivo es un LoRA de rango 16 que se inserta sobre MiniMax-H3 mediante un nodo `LoraLoaderModelOnly` en ComfyUI. Su entrenamiento es experimental y de escala reducida: unas pocas horas sobre 38 clips generados por el autor, según indica la model card. No se detalla la composición del dataset, el número de pasos, la función de pérdida ni si hubo ajuste por refuerzo o preferencias.

El adaptador está diseñado para actuar después de que la pasada de de-rope de ComfyUI-MAINodes haya estirado el reloj temporal del fragmento a regenerar. En los ejemplos publicados, su contribución se mide sobre métricas de continuidad del movimiento (alternancia, tasa) y de objetos inventados, y se combina con el anclaje de los fotogramas primero y último de la ventana. La model card subraya que el anclaje de fotogramas hace la mayor parte del trabajo y no cuesta tiempo adicional; el adaptador convierte capacidad sobrante en suavidad.

## Capacidades
- Generación de vídeo a partir de imagen (pipeline `image-to-video`) sobre el modelo base MiniMax-H3.
- Mejora de la continuidad del movimiento en tramos regenerados con reloj estirado: reduce el avance-tirón fotograma a fotograma en movimiento rápido.
- Corrección de la tasa de movimiento para aproximarla a la que pide el plano (en el ejemplo, 1,416 a 1,011).
- Reducción de objetos inventados en pasadas con anclaje de fotogramas (de 60 a 54 en el ejemplo publicado).
- Integración con ComfyUI: carga con `LoraLoaderModelOnly` y flujos de trabajo exportables en JSON.
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes: es un adaptador de vídeo.
- No se documentan capacidades multilingües ni de audio.

## Casos de uso
- Corrección de movimiento rápido en planos de acción: tras ejecutar la pasada de de-rope con la ventana estirada, se aplica el adaptador a fuerza 0,75 para evitar que los sujetos avancen y se detengan fotograma a fotograma; el caso publicado de anime con espada muestra la alternancia bajando de 0,370 a 0,134.
- Postproducción de clips de 5 s regenerados por tramos: se identifica el intervalo de movimiento rápido, se fijan los fotogramas de entrada y salida a la placa original y se aplica el LoRA solo en esa ventana, manteniendo intacto el resto del plano.
- Flujos de trabajo en ComfyUI con controles reproducibles: el repositorio incluye grafos JSON (`adapter.canvas.json`, `fight_quad.canvas.json`) que se arrastran al lienzo y permiten repetir la configuración exacta de muestra, semilla y ventana.
- Investigación comparativa sobre anclaje temporal y adaptadores LoRA: las métricas publicadas (jitter de 0,103 a 0,006 solo con anclaje; alternancia de 0,129 a 0,093 añadiendo el adaptador) sirven para cuantificar cuánto aporta cada componente y a qué coste en tiempo.
- Integración en pipelines de generación vídeo con nodos personalizados: el adaptador se declara como `base_model_relation: adapter` sobre MiniMax-H3, por lo que encaja en el mismo grafo que el modelo base y no requiere un cargador distinto.
- Evaluación de costes antes de escalar a producción: el ejemplo verificado del 21 de septiembre tardó 65,4 s en completar 124 fotogramas a 1152 × 640 y 24 fps, lo que permite estimar el presupuesto temporal por clip antes de implantarlo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La model card aporta métricas internas de los propios ejemplos, medidas sobre el mismo clip, semilla y grafo:

| Metrica | Base sin adaptador | Con adaptador (0,75 / inject 0,30) |
|---|---|---|
| Alternancia (ventana de movimiento) | 0,370 | 0,134 |
| Tasa de movimiento | 1,416 | 1,011 |
| Tiempo de la ventana | 63,6 s | 49,9 s |
| Alternancia (con anclaje de fotogramas) | 0,129 | 0,093 |
| Objetos inventados (con anclaje) | 60 | 54 |
| Tiempo adicional con anclaje | - | 39 s mas |
| Tono cálido | 1,04 | -1,59 |

La pasada completa de referencia sobre el vídeo entero con reloj estirado tardó 139,9 s.

## Requisitos de hardware
- VRAM estimada: no disponible. El peso del adaptador es de 1,1 GB de repositorio y su uso requiere cargar además MiniMax-H3 y el nodo de de-rope de ComfyUI-MAINodes.
- GPU recomendadas: no disponibles; el gasto real depende de MiniMax-H3, no del LoRA, que no añade VRAM significativa frente al modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-MAINodes y el nodo `LoraLoaderModelOnly`. No se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: en el ejemplo publicado, 49,9 s para la ventana con el adaptador frente a 63,6 s sin él; 65,4 s para el resultado verificado completo (124 fotogramas, 1152 × 640, 24 fps); 139,9 s para la regeneración del clip completo con reloj estirado; en el ejemplo con anclaje, 10 min 41 s en ambos casos y 39 s adicionales al añadir el adaptador.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables de la misma categoría en la información consultada.

## Limitaciones y advertencias
- Es un adaptador dependiente del flujo: necesita la pasada de de-rope de ComfyUI-MAINodes. Usado en una generación texto-a-vídeo normal incurre en los costes sin los beneficios.
- Es una versión piloto entrenada con 38 clips; el propio autor publica en su página de demos dos casos en los que empeora el resultado.
- Mutea el color: en el ejemplo con todo lo demás mejorando, el tono cálido pasa de 1,04 a -1,59.
- El anclaje de los fotogramas primero y último es más eficaz que el adaptador para eliminar saltos en los empalmes; si los empalmes fallan, hay que anclarlos antes de recurrir al LoRA.
- El efecto depende de la configuración: la fuerza 0,75 con inject 0,30 corresponde a la variante de menor invención; no se documentan resultados sistemáticos con fuerza 1,0.
- Sin datos de sesgo, de cobertura de idiomas ni de composición del dataset de entrenamiento, al tratarse de clips generados.
- Licencia MIT: no restringe el uso comercial por sí misma, pero sus términos incluyen la cláusula estándar de exención de garantía, y el uso comercial del modelo base MiniMax-H3 debe comprobarse por separado.
- No hay garantía de estabilidad para vídeo de más de 5 s ni de consistencia temporal fuera de la ventana regenerada.

## Enlaces
- Repository en Hugging Face: https://huggingface.co/MATLOWAI/MiniMax-H3-Motion-Adapter
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Extensión ComfyUI-MAINodes: https://github.com/matlowai/ComfyUI-MAINodes
- Página de demos (incluye los dos casos en que empeora): https://matlowai.github.io/ComfyUI-MAINodes/#adapter
- Instrucciones de reproducción del ejemplo: examples/fight_quad/README.md
- Flujo de trabajo del ejemplo ganador: examples/fight_quad/adapter.canvas.json
- Flujo de trabajo de las cuatro teselas: examples/fight_quad/fight_quad.canvas.json
- Vídeo de origen: examples/fight_quad/seedhunt_20260963_00001_.mp4
- Resultado verificado: examples/fight_quad/winner_verified_20260921.mp4
- Paquete de ejemplo completo: examples/fight_quad_example.zip
- Clip comparativo (movimiento rápido): https://huggingface.co/MATLOWAI/MiniMax-H3-Motion-Adapter/resolve/main/assets/adapter_t2c_insert_quad.mp4
- Clip comparativo (anclaje y anillo de espada): https://huggingface.co/MATLOWAI/MiniMax-H3-Motion-Adapter/resolve/main/assets/adapter_mage_pinned_quad.mp4
