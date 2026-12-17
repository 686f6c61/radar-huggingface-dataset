# banyenbkk/H3_Image_Reference_Fidelity

## Resumen

H3_Image_Reference_Fidelity es un LoRA de edición de imágenes para el modelo base MiniMaxAI/MiniMax-H3-Image, publicado por el usuario banyenbkk en Hugging Face. Su objetivo es corregir la tendencia del modelo base a introducir cambios no solicitados en rasgos faciales, proporciones corporales, expresiones, ropa, accesorios y coloración al editar imágenes de referencia. El LoRA mejora la fidelidad a la referencia sin imponer rigidez espacial, permitiendo cambios naturales de postura, orientación, encuadre y entorno.

El adaptador se entrenó con 292 pares direccionales de edición generados a partir de 150 fotografías de 50 sujetos adultos, con rango de red 16 y alpha 16. Se distribuye en varios checkpoints de aproximadamente 149 MB cada uno, siendo H3_Image_Fidelity_E10.safetensors el recomendado por el autor. El repositorio completo ocupa 0,9 GB. Es relevante porque aborda un problema recurrente en edición de imagen con modelos de difusión: la deriva de identidad y de detalles incidentales cuando se pide una transformación concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMaxAI/MiniMax-H3-Image |
| Parámetros totales | No disponible (rango 16, alpha 16; cada checkpoint ~149 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | safetensors |
| Pipeline | image-to-image |
| Tamaño del repositorio | 0,9 GB |
| Checkpoints disponibles | E06, E08, E10 (recomendado), E12, E14, E16, Full |
| Fuerza recomendada | 1.0 |
| Trigger word | Ninguna |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 entrenado sobre el modelo base MiniMax H3 Image mediante el trainer Fizgig, en modalidad "H3 Image Edit LoRA". El conjunto de datos consta de 50 sujetos adultos únicos, con tres fotografías por sujeto extraídas de vídeo real, capturando a la misma persona en distintos ángulos, distancias, orientaciones, expresiones y posturas pero con continuidad en apariencia física, ropa y accesorios. Cada trío de fotografías genera seis pares direccionales (A→B, A→C, B→A, B→C, C→A, C→B), lo que produjo 300 pares iniciales a partir de 150 fotografías únicas; ocho pares se eliminaron en la validación de relación de aspecto, quedando 292 pares de entrenamiento.

Cada par recibió una leyenda de transformación direccional generada localmente con Ternary Bonsai 2 27B con acceso a ambas fotografías. Las leyendas describen los cambios entre imágenes en lugar de la identidad o características físicas del sujeto, con la intención de enseñar al modelo a transformar preservando lo que no cambia. El dataset incluye distintas edades, tipos de cuerpo, estructuras faciales, ropa, entornos, condiciones de iluminación y composiciones fotográficas. Parámetros de entrenamiento destacados: learning rate inicial 0,00028, resolución 0,5 MP, semilla 42, EMA 0,98, learning rate adaptativo desactivado, context LoRA ninguno, training adapter activado, likeness optimization desactivado, auto-recaption desactivado, checkpoint cada 2 épocas, GPU NVIDIA RTX 5060 Ti 16 GB y 64 GB de RAM de sistema.

## Capacidades

- Edición de imagen image-to-image con preservación de identidad y detalles de referencia.
- Mejora de la preservación de geometría facial y proporciones corporales.
- Retención de expresiones faciales sutiles.
- Mejor conservación de ropa, accesorios y detalles incidentales de la referencia.
- Preservación de la coloración original y características fotográficas.
- Reducción de la tendencia a importar la pose original de la referencia en una escena nueva.
- Mayor flexibilidad al cambiar orientación y postura del sujeto.
- Compatibilidad con referencias ilustrativas pese a que el entrenamiento fue solo con fotografías.
- Capacidad de manejar referencias y turnarounds de objetos no humanos (por ejemplo, relojes), aunque el dataset solo contenía sujetos humanos.
- No es un LoRA de identidad específico de un sujeto ni un LoRA estético: busca mejorar el comportamiento de edición de H3 Image de forma general.
- Uso mediante LoRA loader estándar en ComfyUI.

## Casos de uso

- Inserción de escenas con fidelidad de referencia: el LoRA permite introducir a un sujeto en un entorno nuevo (por ejemplo, una cafetería) conservando horquillas, cordón, bolso de hombro, rasgos faciales, expresión y coloración original, mientras se admite un cambio natural de postura y entorno.
- Edición de retratos con control de identidad: al pedir cambios de encuadre o iluminación, el adaptador reduce la deriva de rasgos faciales y proporciones que el modelo base introduce sin instrucción explícita.
- Turnarounds de personajes: útil para generar vistas de un personaje desde distintos ángulos preservando geometría facial distintiva, expresión y características físicas a lo largo de las vistas.
- Referencias ilustrativas: aunque el entrenamiento fue solo fotográfico, el LoRA mantiene el diseño del personaje y el estilo ilustrativo al cambiar postura, lo que sirve en flujos de arte digital con referencias de personaje.
- Edición de objetos no humanos: turnarounds y cambios de escena de objetos (por ejemplo, un reloj) conservando detalles como la sombra de la aguja y el apoyo correcto sobre la superficie.
- Flujos de trabajo en ComfyUI: integración directa mediante LoRA loader estándar con instrucciones positivas que describan qué preservar y qué transformar; se recomienda evitar instrucciones negativas detalladas para no introducir conceptos visuales no deseados.
- Ajuste fino de intensidad y época: el autor ofrece checkpoints de las épocas 6 a 16 y un export final para que el usuario seleccione el equilibrio entre fidelidad y flexibilidad compositiva según su caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador pesa ~149 MB por checkpoint y se carga sobre MiniMax H3 Image, cuyo requisito de VRAM no se especifica en la información proporcionada.
- GPU recomendadas: no disponible; el entrenamiento del LoRA se realizó en una NVIDIA RTX 5060 Ti de 16 GB, lo que indica que el ajuste cabe en una GPU de consumo de 16 GB.
- Cabe en GPU de consumo: sí para el entrenamiento del adaptador según el dato del autor (RTX 5060 Ti 16 GB); la inferencia depende del modelo base, cuyo requisito no se detalla.
- Opciones de despliegue: ComfyUI con LoRA loader estándar; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un LoRA de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de fidelidad de referencia para edición de imagen) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El entrenamiento se realizó exclusivamente con fotografías de personas; no se incluyeron ilustraciones en el dataset, aunque el autor reporta compatibilidad observada con referencias ilustrativas.
- El dataset solo contenía sujetos humanos; el manejo de objetos no humanos se observa como capacidad emergente, no como objetivo de entrenamiento.
- Los checkpoints posteriores a la época 10 pueden introducir encuadres más cerrados u otras preferencias compositivas menores; el autor recomienda E10 como equilibrio.
- Las instrucciones negativas detalladas pueden introducir conceptos visuales no deseados en la generación; se recomienda usar instrucciones positivas.
- Licencia: minimax-h3-image-community-license-agreement; es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- No es un LoRA de identidad específico ni estético; su uso está orientado a edición image-to-image y edición basada en referencia.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; el dataset incluye distintas edades, tipos de cuerpo, estructuras faciales, ropa, entornos e iluminación, pero no se detalla su composición demográfica.
- El repositorio tiene 0 descargas y 46 likes en el momento de la consulta; es un adaptador reciente (creado el 2026-12-05) sin validación comunitaria extensa.
- No se especifican idiomas soportados ni longitud de contexto, datos no aplicables o no disponibles para este tipo de adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/banyenbkk/H3_Image_Reference_Fidelity
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
