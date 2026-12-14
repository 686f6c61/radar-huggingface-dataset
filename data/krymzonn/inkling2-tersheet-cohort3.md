# krymzonn/inkling2-tersheet-cohort3

## Resumen

Tersheet (ters-5Pd2) es un adaptador LoRA entrenado mediante DPO sobre el modelo post-entrenado Inkling-2-Mini de Thinking Machines. Lo desarrolla el equipo liderado por krymzonn en el marco de la competición White Circle Halo (`ft-inkling`). El adaptador resuelve una tarea muy concreta: a partir de un artículo de Wikipedia en inglés, generar un folleto de una sola página A4 en formato editable. Para ello el modelo produce primero un esquema Kospec (`kos`) y después código fuente Typst (`typst`), que un renderizador externo (Halo) convierte en SVG para los gráficos, compila a PDF y valida el diseño.

La relevancia del adaptador es doble. Por un lado demuestra que un ajuste fino con DPO puede llevar una capacidad prácticamente inexistente en el modelo base (cero páginas Gold de 48 en stock Mini) a un rendimiento moderado pero real (22,33 Gold de media en 48 intentos). Por otro lado documenta con transparencia un coste claro: la competencia general del modelo se degrada, especialmente el uso de herramientas, que cae del 90,0 % al 56,7 % en una prueba separada.

El adaptador no incluye pesos base: es un conjunto de tres ficheros (adapter_model.safetensors, router_design.json y adapter_config.json) que requiere el tokenizer de la revisión fcd43a42 de Inkling-2-Mini y el cargador Halo específico de la competición. No es cargable con PEFT genérico ni fusionable de forma estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre transformer Inkling-2-Mini (post-entrenado); incluye router_design.json con lógica de enrutado y pasadas repetidas |
| Parametros totales | no disponible (adaptador, no modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los textos de evaluación se recortaron a 8.500 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, sin fusionar) |

## Arquitectura y entrenamiento

El adaptador se construye sobre la revisión fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 de thinkingmachines/Inkling-2-Mini, un modelo post-entrenado. El ajuste es un LoRA (configuración PEFT 0.22.0) entrenado con DPO en una etapa denominada `cohort3-v5-dpo-stage2-v1`; los ficheros publicados corresponden tanto al guardado final como a la época 2 de esa etapa. El conjunto de datos de entrenamiento es el Cohort-3, publicado por el mismo autor.

La innovación técnica principal no está en el adaptador en sí, sino en el sistema que lo rodea. El fichero `router_design.json` (esquema 5) vincula la revisión base, los pesos, la configuración y los controles de bucle, y define pasadas repetidas y lógica de enrutado que no pueden reconstruirse con una carga PEFT genérica. La evaluación se realizó con Hugging Face Jobs, muestreando cada modelo una vez por ítem y semilla sobre los mismos artículos y 200 ítems de habilidad general. Se congelaron 24 artículos cortos y 24 largos (44 textos completos limpios y cuatro recortados en líneas completas para caber en 8.500 tokens) antes del entrenamiento. La semilla 42 sirvió para seleccionar el checkpoint; las semillas 17 y 73 se usaron para la validación.

## Capacidades

- Generación de esquemas estructurados en formato Kospec (`kos`) a partir de texto fuente en inglés.
- Generación de código Typst (`typst`) para maquetación de documentos A4 de una página.
- Referencia a gráficos opcionales mediante `#fig` y datos de plot que el renderizador Halo convierte a SVG.
- Producción de documentos con validación de diseño por niveles: Bronze+ (PDF A4 válido con desbordamientos), Silver+ (compilación de una página sin advertencias) y Gold (página limpia sin hallazgos de estructura, cabecera o gráficos).
- Ilustraciones: en el conjunto Showcase-16 generó 37 PDF ilustrados de 48 intentos (24 líneas temporales, 9 gráficos de barras y 4 diagramas de flujo).
- Capacidades generales heredadas del modelo base (conocimiento, matemáticas, seguimiento de instrucciones y uso de herramientas), aunque degradadas respecto al stock Mini.
- No soporta de forma fiable tool calling ni agentes que requieran llamadas exactas: el rendimiento en herramientas cae del 90,0 % al 56,7 %.

## Casos de uso

- Generación de folletos divulgativos a partir de artículos: el adaptador convierte un texto de Wikipedia en un esquema y código Typst que Halo compila a un PDF A4 de una página. Es adecuado porque el modelo ha sido entrenado específicamente para esa plantilla y ese flujo de dos pasos.
- Prototipado rápido de maquetación editorial: equipos que necesiten borradores de una página con gráficos pueden usar el adaptador para generar el Typst inicial y revisarlo manualmente antes de imprimir.
- Evaluación de pipelines de compilación Typst: sirve como generador de casos de prueba realistas para validar renderizadores, comprobadores de diseño y conversores de datos a SVG.
- Investigación sobre DPO aplicado a tareas de formato: el adaptador y su dataset Cohort-3 permiten reproducir el experimento y estudiar el equilibrio entre especialización y pérdida de habilidades generales.
- Generación de líneas temporales y gráficos de barras a partir de datos de un artículo: en Showcase-16 produjo 24 líneas temporales y 9 gráficos de barras, útiles como borradores visuales que luego se revisan con la fuente abierta.
- Docencia y demostraciones de ajuste fino: el caso ilustra con métricas concretas (Gold de 0 a 22,33) cómo un adaptador pequeño puede transformar una capacidad ausente en el modelo base, y a qué coste.
- No es adecuado para agentes autónomos ni para pipelines que dependan de llamadas a herramientas exactas, dado el descenso documentado en esa métrica.

## Benchmarks y rendimiento

Resultados del adaptador frente a stock Mini en Eval-48 (48 artículos, tres semillas). Los recuentos son acumulativos.

| Metrica | Stock Mini | Ters-5Pd2 |
|---|---:|---:|
| Gold /48 (media de semillas) | 0 | 22,33 |
| Silver+ /48 (media) | 8 | 28 |
| Bronze+ /48 (media) | 8 | 32,33 |
| Sheet /100 (media) | 8,13 | 53,54 |
| Retention /200 (media) | 168,33 | 148,33 |
| Tools /50 (media) | 45 | 28,33 |

Desglose por semilla (Gold /48): semilla 17, 0 → 21; semilla 42, 0 → 23; semilla 73, 0 → 23. En las semillas 17 y 73, Gold pasó de 0 a 44/96 intentos. Con tres intentos por artículo, 38/48 alcanzaron Gold al menos una vez y 8/48 las tres veces.

En 144 intentos por modelo, las páginas únicas sin advertencias subieron de 24 a 84 y las Gold de 0 a 67; 59 de esas 67 Gold contenían un gráfico visible. Fidelidad a la fuente: solo 36/67 borradores Gold no tenían avisos, cubriendo 26/48 artículos. Habilidades generales: el uso de herramientas cayó de 135 a 85 aciertos en 150 intentos (50 de las 60 pérdidas netas); conocimiento, matemáticas y seguimiento de instrucciones combinados pasaron de 370 a 360 sobre 450. En Showcase-16, 37 PDF ilustrados de 48 intentos, de los cuales 27 Gold y 16 sin avisos.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Inkling-2-Mini, cuyos pesos no se publican en este repositorio.
- GPU recomendada por el autor: una H200 para ejecutar el flujo completo desde el checkout de la competición.
- Entorno de ejecución: imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`, con el dataset montado en `/data`.
- Cabe en GPU de consumo: no disponible; el sistema de referencia usa H200 y el cargador Halo específico.
- Opciones de despliegue: cargador Halo de la competición con `router_design.json`; PEFT genérico, vLLM, llama.cpp, Ollama o TGI no pueden reconstruir las pasadas repetidas ni la lógica de enrutado.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,1 GB (solo adaptador y ficheros de configuración).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Gold /48 | Tools | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ters-5Pd2 (este adaptador) | no disponible (LoRA) | no disponible | 22,33 | 56,7 % | Apache 2.0 | Hugging Face, requiere Halo |
| Inkling-2-Mini (stock) | no disponible | no disponible | 0 | 90,0 % | no disponible en la información | Hugging Face (Thinking Machines) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado solo para inglés y para la plantilla de folleto A4 de la competición; los propios autores advierten que los resultados no establecen rendimiento fuera de Wikipedia en inglés ni de esa plantilla.
- Fidelidad limitada: incluso una página Gold puede contener errores. Un borrador Gold sin avisos (Diego Biseswar, semilla 42) convirtió "30 league matches" del esquema en "30 league goals" impresos. Hay que usar el adaptador con la fuente abierta y revisar nombres, cantidades, calificativos y gráficos antes de imprimir.
- Degradación de uso de herramientas: de 90,0 % a 56,7 %; en 30 de 65 fallos, las llamadas y argumentos correctos iban precedidos de una introducción visible que el evaluador prohíbe. No usar en agentes que exijan llamadas exactas.
- Pérdida de habilidades generales: retención de 168,33 a 148,33 sobre 200; conocimiento, matemáticas e instrucción combinados de 370 a 360 sobre 450. La caída superó el límite interno del 5 % en herramientas en todas las semillas y en matemáticas en la semilla 73.
- Dificultad con gráficos: 26 de 47 fallos del adaptador reportaron `figure.svg` ausente, a veces junto a otros errores.
- Carga no estándar: requiere el cargador Halo y los tres ficheros raíz juntos; PEFT genérico o la fusión de pesos no reproducen el comportamiento.
- Licencia Apache 2.0 para el adaptador, pero el modelo base y sus términos de uso deben verificarse por separado antes de un despliegue comercial.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible; la evaluación de fidelidad a la fuente detectó afirmaciones no respaldadas, asociaciones erróneas y pérdida de calificativos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/krymzonn/inkling2-tersheet-cohort3
- Modelo base Inkling-2-Mini (revisión fcd43a42): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset Cohort-3: https://huggingface.co/datasets/krymzonn/inkling2-tersheet-cohort3-data
- Writeup del proyecto: https://krymzonn-tersheet.static.hf.space/
- Código público: enlace pendiente de publicación según el autor (no disponible)
