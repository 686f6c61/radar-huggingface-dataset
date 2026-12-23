# deep1024/dimbench-drawing-to-cad-qwen3-vl-4b-lora

## Resumen

DimBench drawing-to-CAD es un adaptador LoRA sobre el modelo de vision-lenguaje Qwen3-VL-4B (en su variante afinada `deep1024/dimbench-rfq-qwen3-vl-4b-grpo`) que convierte planos de fabricacion mecanica en codigo Python ejecutable con CadQuery. El objetivo es cerrar la brecha entre leer un plano tecnico y generar el programa parametrizado que construye la pieza solida correspondiente, una tarea que el modelo base resuelve practicamente a cero. El adaptador se entrena con 1.496 planos sinteticos y sus programas CadQuery asociados, y se evalua sobre 60 planos de test generados por el mismo generador con semillas distintas.

Se trata de un modelo de investigacion temprano, con resultados modestos: acierta la pieza exacta en 13 de 60 casos (21,7%), aunque produce codigo que compila y construye un solido en el 97% de los casos. La mejora respecto al modelo base (0 de 60 exactos) demuestra que el enfoque de ajuste fino con LoRA sobre un VLM de 4B es viable para esta tarea, aunque las limitaciones de lectura de cotas y la dependencia del generador sintetico lo alejan todavia de un uso en produccion.

La relevancia actual radica en el creciente interes por automatizar el paso de plano a modelo CAD en flujos de fabricacion, donde los VLM de codigo abierto de 4B parametros permiten experimentar con hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre Qwen3-VL-4B (transformer vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion del modelo de lenguaje de Qwen3-VL-4B mediante LoRA con rango 16 y alpha 32. El ajuste es de tipo supervisado (SFT) sobre pares imagen-codigo: 1.496 planos sinteticos con sus programas CadQuery, generados con el mismo generador que el conjunto de test pero con semillas aleatorias distintas. No se uso ninguna pieza del test en entrenamiento.

El entrenamiento duro 187 pasos con lotes de 8 planos, tasa de aprendizaje 1e-4 con decaimiento coseno, en fp16, durante 41 minutos en una NVIDIA A100. Estaba planificado para 272 pasos y se detuvo antes. El modelo base (`deep1024/dimbench-rfq-qwen3-vl-4b-grpo`) fue entrenado previamente para leer planos, pero puntua cerca de cero al escribir programas CAD, lo que motiva este segundo ajuste especifico.

## Capacidades

- Generacion de codigo Python con la libreria CadQuery a partir de una imagen de plano tecnico.
- Interpretacion de planos de mecanizado sinteticos: bloques fresados (taladros, un bolsillo, chaflanes o radios en esquinas) y ejes torneados (escalones, una ranura, un taladro transversal).
- Generacion de codigo que compila y construye un solido en el 97% de los casos de test.
- Capacidad de lectura de cotas numericas en la imagen, con precision desigual segun la orientacion del texto.
- No dispone de tool calling ni de modo de razonamiento explicito documentado.
- Capacidad multilingue no documentada; solo se declara ingles.

## Casos de uso

- Prototipado rapido de piezas mecanicas: a partir de un plano sintetico o digitalizado se obtiene un programa CadQuery que el ingeniero puede revisar y ejecutar para generar el modelo 3D, acelerando la iteracion en fases de diseno conceptual.
- Generacion de codigo CAD para automatizacion de catalogos: el modelo puede producir scripts parametrizados de piezas estandar (bloques con taladros, ejes escalonados) que luego se integran en pipelines de generacion de bibliotecas de componentes.
- Asistencia en entornos educativos de diseno mecanico: como generador de borradores de codigo CadQuery que el estudiante compara con el plano y corrige, aprovechando que el modelo produce codigo valido en la mayoria de casos.
- Investigacion en vision-lenguaje aplicada a documentacion tecnica: sirve como punto de partida (baseline) para experimentar con tecnicas de SFT, RLHF o decodificacion especulativa sobre tareas de plano a CAD.
- Extraccion de dimensiones y generacion de codigo en pipelines de verificacion: el modelo puede proponer un programa que se ejecuta en sandbox y se compara geometricamente con el plano, usando la comparacion como filtro automatico de calidad.
- Generacion de datos sinteticos de entrenamiento: los programas CadQuery producidos pueden servir como semilla para aumentar un dataset de pares plano-codigo en tareas de fabricacion.

## Benchmarks y rendimiento

Evaluacion sobre 60 planos sinteticos de test (40 bloques fresados y 20 ejes torneados), una respuesta greedy por plano, hasta 640 tokens nuevos, en fp16. Cada programa se ejecuto y su solido se comparo con el verdadero.

| Metrica | Este modelo | Modelo base (RFQ GRPO) | Qwen3-VL-4B sin entrenar |
|---|---|---|---|
| El programa construye un solido | 97% | 13% | 20% |
| Tamano global correcto | 55% | 2% | 2% |
| Detalle | 37,4% | 0,5% | 0,5% |
| Exactamente correcto | 13 de 60 | 0 de 60 | 0 de 60 |

El detalle se define como 100% para la pieza correcta y 0% para su stock plano (bloque o cilindro sin caracteristicas). El intervalo de confianza al 95% para el 37,4% de detalle es 27% a 49%.

- Los ejes torneados son mucho mas faciles que los bloques: 70,1% de detalle y 9 de 20 exactos, frente a 21,0% y 4 de 40 en bloques.
- La comparativa no es completamente justa: los otros dos modelos escriben programas mas largos y el limite de longitud corto 32 y 42 de sus 60 respuestas respectivamente. Sobre las respuestas que terminaron puntuan 1,1% y 1,8%.
- Un metodo mas simple supera el 0,5% sin este entrenamiento: cuando el modelo base solo lista las medidas y un codigo fijo construye la pieza, alcanza 11,6% en los mismos 60 planos (medido en otra GPU, una T4).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-VL-4B en fp16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA anade una cantidad despreciable de parametros.
- GPU recomendadas: NVIDIA A100 (usada en entrenamiento), H100, o GPUs consumer de gama alta como RTX 4090 (24 GB) para inferencia en fp16.
- Cabe en GPU consumer: si, en tarjetas con al menos 10-12 GB de VRAM (RTX 3080, 3090, 4080, 4090) en fp16; con cuantizacion del modelo base (no documentada para este adaptador) podria caber en GPUs de 8 GB.
- Opciones de despliegue: transformers con PEFT (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador concreto.
- Latencia y throughput: no disponibles. El entrenamiento completo duro 41 minutos en una A100 para 187 pasos con lotes de 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exacto en 60 planos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DimBench drawing-to-CAD (este) | LoRA sobre 4B | No disponible | 13 de 60 | Apache 2.0 | Hugging Face |
| deep1024/dimbench-rfq-qwen3-vl-4b-grpo | 4B | No disponible | 0 de 60 | No disponible | Hugging Face |
| Qwen3-VL-4B sin entrenar | 4B | No disponible | 0 de 60 | No disponible | Hugging Face |

No se dispone de comparativas con otros modelos especializados en plano a CAD en la informacion proporcionada.

## Limitaciones y advertencias

- Solo dos tipos de pieza: bloques fresados (taladros, un bolsillo, chaflanes o radios en esquinas) y ejes torneados (escalones, una ranura, un taladro transversal).
- Mismo generador para entrenamiento y test: las puntuaciones no dicen nada sobre planos reales, escaneos u otros estilos de dibujo.
- Evaluacion limitada: 60 planos de test, una sola ejecucion de entrenamiento y una sola semilla.
- Errores de lectura de cotas: el texto impreso en vertical parece ser una causa importante. En los 40 bloques, la longitud (normalmente impresa en horizontal) fue correcta 39 veces, pero el ancho y la altura (normalmente en vertical) solo 31 y 30 veces.
- Posiciones de taladros: punto debil adicional, con todas las posiciones correctas en solo 11 de 40 bloques.
- Riesgo de generar codigo incorrecto o inseguro: la model card recomienda leer el codigo antes de ejecutarlo y hacerlo en un sandbox.
- No fabricar piezas a partir de su salida sin verificar contra el plano.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base tiene licencia no disponible en la informacion proporcionada.
- Solo soporta ingles.

## Enlaces

- Hugging Face: https://huggingface.co/deep1024/dimbench-drawing-to-cad-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- CadQuery (repositorio): https://github.com/CadQuery/cadquery
