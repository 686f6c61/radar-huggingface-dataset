# flrngel/westward-d1-halo-r850

## Resumen

Westward D1 R850 es un adaptador de clasificación de maniobras entrenado sobre el modelo LiquidAI D1 2B en su variante cuantizada a 4 bits para MLX. Lo desarrolla el usuario flrngel en el contexto de la competición White Circle Halo (equipo `ft-hf`), y no es un modelo de lenguaje completo, sino una cabeza de clasificación personalizada (`maneuver-head.safetensors`) que añade un residuo aprendido sobre las probabilidades de maniobra que emite el backbone congelado de LiquidAI D1.

El adaptador aprende 265 coeficientes a partir de 121 ejemplos del dataset `flrngel/westward-d1-r850-decisions`, y se utiliza con un evaluador portable (`evaluate.pyz`) que puntúa características precalculadas de forma independiente al simulador. Su propósito es mejorar la selección de maniobras en un entorno de simulación de conducción, no la generación de texto.

Es relevante únicamente dentro de su nicho: investigación en simulación y competiciones de agentes. No es un modelo de propósito general, no está pensado para producción y su licencia y alcance están restringidos a ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificación (adaptador) sobre backbone LiquidAI D1 2B; el adaptador añade un residuo aprendido sobre las probabilidades de maniobra |
| Parametros totales | 265 coeficientes en la cabeza; el backbone base no se incluye en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm-open-license-v1.0`), etiquetada como `other` |
| Formato de pesos | safetensors (`maneuver-head.safetensors`), más `evaluate.pyz` y `local-r850.zip` |

## Arquitectura y entrenamiento

El adaptador no contiene el backbone ni pesos PEFT LoRA. La columna vertebral es el modelo LiquidAI D1 2B en versión MLX 4 bits, que permanece congelado y produce una representación de respuesta condicionada por cámara. Sobre esa representación, la nueva cabeza aprende 265 coeficientes mediante Halo ClassificationTrainer, en un único trabajo sobre una GPU H100 en Modal. El entrenamiento se realizó con 121 ejemplos del dataset `flrngel/westward-d1-r850-decisions`.

La innovación técnica es limitada y específica del dominio: el adaptador inyecta un residuo aprendido sobre las probabilidades de las maniobras disponibles para el D1 congelado. Requiere la revisión exacta del backbone `afeb4a3141bf4040cbc312d0ccc14eac719024c5`, la representación de entrada condicionada por cámara y un menú de maniobras compatible. El evaluador incluido puntúa características precalculadas y es independiente del simulador; para pruebas en bucle cerrado se debe usar el ensamblador documentado y el simulador completo.

## Capacidades

- Clasificación de maniobras de conducción en un entorno de simulación, añadiendo un residuo sobre las probabilidades del backbone LiquidAI D1.
- Puntuación de decisiones precalculadas mediante el evaluador portable `evaluate.pyz` con el flag `--paired`.
- Evaluación en bucle cerrado dentro del simulador Halo Hopper 1.3.0, previo ensamblado con `local-r850.zip`.
- Comparación de decisiones en distintos órdenes de presentación (según la model card, las mismas decisiones se puntuaron en tres órdenes).
- No soporta generación de texto, tool calling, agentes multi-paso, visión general ni audio; su alcance es la clasificación de maniobras.
- Idioma: inglés.

## Casos de uso

- Investigación en simulación de conducción: el adaptador permite evaluar si una política de maniobras mejora al añadir un residuo aprendido sobre el backbone congelado, usando el evaluador portable sobre características precalculadas.
- Diagnóstico de políticas existentes: con el conjunto de 58 casos de test inspeccionados previamente, se puede comparar la lectura base (55 aciertos) frente a la adaptada (57 aciertos) y analizar los dos casos corregidos, ambos reinicios cautelosos.
- Pruebas en bucle cerrado: extrayendo `local-r850.zip` y siguiendo las instrucciones de ensamblado de `competition/westward/README.md`, se puede ejecutar el simulador completo con la nueva cabeza Halo exportada.
- Validación de ensamblado: los chequeos de `assembly.json` cubren los 206 ejemplos y los arrays auxiliares sin cambios, lo que permite verificar la integridad antes de lanzar simulaciones.
- Reproducibilidad de experimentos: las sumas SHA-256 publicadas para `maneuver-head.safetensors`, `evaluate.pyz` y `local-r850.zip` permiten verificar artefactos en pipelines de investigación.
- Estudio de robustez ante fallos de percepción: la model card advierte de que los fallos de percepción y las salidas previas pueden acumularse en conducción interactiva, lo que hace del adaptador una herramienta para estudiar ese fenómeno en simulación.

## Benchmarks y rendimiento

| Metrica | Base (readout sin adaptar) | Adaptado |
|---|---|---|
| Casos de test inspeccionados | 58 | 58 |
| Etiquetas coincidentes | 55 | 57 |
| Correcciones | — | 2 (reinicios cautelosos) |
| Fallo restante | — | 1 aproximación a cruce con rendición temprana |

La model card indica expresamente que esta comparación no mide tiempo de viaje ni trayectos muestreados de forma independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone es LiquidAI D1 2B en MLX 4 bits, por lo que se espera un consumo moderado, pero no se publican cifras.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; MLX está orientado a Apple Silicon, lo que condiciona el despliegue.
- Opciones de despliegue: MLX (librería declarada), evaluador portable `evaluate.pyz` y simulador Halo Hopper 1.3.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Westward D1 R850 (este) | 265 coeficientes de cabeza + backbone D1 2B | No disponible | 57/58 en test diagnóstico | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI D1 2B MLX 4-bit (base) | 2B | No disponible | 55/58 en el mismo test | Según modelo base | Hugging Face |
| Otros adaptadores de la competición White Circle Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables de la misma categoría fuera del propio backbone y del ecosistema de la competición.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- El adaptador no incluye el backbone ni pesos PEFT LoRA; requiere la revisión exacta `afeb4a3141bf4040cbc312d0ccc14eac719024c5` de LiquidAI D1 y un menú de maniobras compatible.
- La comparación de 58 casos no mide tiempo de viaje ni trayectos muestreados de forma independiente; sus conclusiones son limitadas.
- En conducción interactiva, los fallos de percepción y las salidas previas pueden acumularse, degradando el comportamiento.
- El proyecto está declarado exclusivamente para investigación en simulación; no debe usarse en producción ni en sistemas reales.
- Idioma limitado a inglés.
- Licencia LFM Open License v1.0 con etiqueta `other`: es necesario revisar los términos para cualquier uso comercial; los datos y pesos están sujetos a la licencia adjunta y a la atribución del mapa del simulador.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; el alcance es clasificación de maniobras, no generación abierta.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flrngel/westward-d1-halo-r850
- Writeup del proyecto: https://huggingface.co/spaces/flrngel/westward
- Modelo base: https://huggingface.co/LiquidAI/d1-2B-MLX-4bit
- Dataset de decisiones: https://huggingface.co/datasets/flrngel/westward-d1-r850-decisions
- Resultados de test: `test.json` (en el repositorio)
- Validación: `validation.json` (en el repositorio)
- Entrenamiento: `training.json` (en el repositorio)
- Hardware: `hardware.json` (en el repositorio)
- Chequeos de ensamblado: `assembly.json` (en el repositorio)
- Instrucciones de ensamblado: `competition/westward/README.md` (en el repositorio)
