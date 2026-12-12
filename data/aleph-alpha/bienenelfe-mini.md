# Aleph-Alpha/Bienenelfe-Mini

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Aleph Alpha Research GmbH, la rama de investigación de la compania alemana Aleph Alpha. Con 11.900 millones de parametros totales y solo 650 millones activos por token, es el miembro mas pequeno de la familia Bienenelfe, disenado como modelo de escala reducida que conserva la arquitectura de Bienenelfe 1 para facilitar experimentacion academica con modelos dispersos.

El modelo se entrena desde cero con la receta de Bienenelfe 1 (10 billones de tokens de preentrenamiento, 2 billones adicionales de mid-training y 100.000 millones de tokens de contexto largo) y se postentrena con una version actualizada de la receta de Bienenelfe 1.1 a escala reducida. Soporta modo de razonamiento, tool calling y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.048.576.

Su relevancia radica en que pocos modelos MoE abiertos caben en presupuestos de computo academicos: Bienenelfe-Mini permite entrenar, ajustar y sondear un modelo disperso real sin necesidad de infraestructura de gran escala. Aleph Alpha es explicito al senalar que no es un modelo frontera ni esta pensado para produccion, sino para investigacion y experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 50 capas MoE (384 expertos enrutados, 6 seleccionados por token, 1 experto compartido); atencion deslizante 4:1 respecto a atencion completa |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 645.767.424 (0,65B) por token |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens (se recomienda ≤262.144 para tareas complejas) |
| Tipos de cuantizacion | FP8 (checkpoint principal) y BF16 (ramas `rl-step<step>-bf16`); versiones GGUF publicadas |
| Idiomas soportados | Aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 y BF16); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

Bienenelfe-Mini es un transformer MoE con 50 capas, 384 expertos enrutados de los que se seleccionan 6 por token, mas un experto compartido. La atencion combina ventanas deslizantes y atencion completa en proporcion 4:1, y el entrenamiento utiliza el optimizador Muon. La anchura del modelo es aproximadamente 2,5 veces menor que la de Bienenelfe 1, con tasa de aprendizaje y tamano de batch ajustados en consecuencia.

El preentrenamiento parte de cero con 10 billones de tokens, seguido de 2 billones de tokens de mid-training y 100.000 millones de tokens de contexto largo. El postentrenamiento combina SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total asciende a 5,05×10²² FLOPs para todas las fases del modelo, y a 1,85×10²³ FLOPs si se incluye la generacion de datos sinteticos. El checkpoint principal corresponde al paso 2.000 de RL en FP8; se publican tambien ramas intermedias cada 500 pasos en BF16, incluida una variante con destilacion on-policy desde Bienenelfe 1.1.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Modo de razonamiento explicito (reasoning mode) con etiquetas think.
- Tool calling y function calling, con parser de razonamiento integrado en el plugin de vLLM.
- Razonamiento multi-paso y flujos agenticos.
- Generacion de codigo y asistencia en programacion.
- Recuperacion aumentada (RAG) sobre contextos largos gracias a la ventana de 262.144 tokens.
- Capacidades matematicas y de resolucion de problemas, reforzadas via RL.
- Soporte bilingue aleman-ingles nativo, no solo traducido.

## Casos de uso

- Investigacion academica sobre modelos MoE: permite entrenar, ajustar y sondear un modelo disperso real con recursos limitados, ya que solo activa 0,65B parametros por token y los pesos en FP8 ocupan unos 12,2 GB.
- Experimentos de interpretabilidad y probing: la arquitectura de 384 expertos con 6 activos por token facilita estudiar el enrutamiento y la especializacion de expertos sin el coste de un modelo frontera.
- Evaluacion de tecnicas de postentrenamiento: las ramas intermedias de RL (cada 500 pasos, en BF16) permiten analizar la evolucion del modelo durante el RL y comparar runs con y sin destilacion on-policy.
- Desarrollo de pipelines RAG bilingues: la ventana de 262.144 tokens y el soporte nativo de aleman e ingles lo hacen util para prototipos de recuperacion y respuesta sobre documentos largos en entornos de investigacion.
- Pruebas de agentes y tool calling: sirve como banco de pruebas de bajo coste para validar disenos de agentes multi-paso antes de migrar a modelos mayores.
- Fine-tuning y adaptacion de dominio: al estar bajo licencia Apache 2.0 y caber en una sola GPU (A100 en BF16, H100 o B200 en FP8), es adecuado para experimentos de ajuste supervisado y LoRA en laboratorios con presupuesto acotado.
- Generacion de codigo en entornos de investigacion: util para prototipar asistentes de programacion y evaluar estrategias de tool calling, no para despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; Aleph Alpha declara explicitamente que el modelo "no hace afirmaciones de frontera" y que se trata de un MoE pequeno bien entrenado, no de un sustituto de Bienenelfe 1.1.

## Requisitos de hardware

- VRAM estimada: FP8 requiere aproximadamente 12,2 GB solo para pesos; BF16 requiere aproximadamente 23,8 GB. A esto hay que sumar la cache KV, que con contexto largo puede crecer de forma significativa.
- GPU recomendadas: una H100 o B200 con soporte nativo de FP8 para el checkpoint principal; una A100 para la version BF16 (`rl-step2000-bf16`).
- Cabe en GPU de consumo solo en cuantizaciones GGUF agresivas; el autor no documenta requisitos para consumer GPU y desaconseja el despliegue en produccion.
- Despliegue: vLLM con el paquete `aleph-alpha-inference` (plugin Bienenelfe), o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`. Tambien hay versiones GGUF para llama.cpp u Ollama, aunque no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini | 11,9B | 0,65B | 262.144 (hasta 1.048.576) | Apache 2.0 | MoE bilingue DE/EN, orientado a investigacion |
| Bienenelfe 1.1 | no disponible | no disponible | no disponible | no disponible | Modelo mayor de la misma familia; referencia de receta |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion disponible, por lo que la comparativa se limita a parametros y contexto.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta destinado a integracion en sistemas de IA, uso en produccion ni ninguna otra forma de despliegue; su proposito es la investigacion.
- Solo soporta aleman e ingles de forma nativa; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no se detallan en la model card; se remite a un documento separado de uso responsable (RESPONSIBLE_USE.md).
- La ventana de contexto de 1.048.576 tokens es una extension; el propio autor recomienda no superar 262.144 tokens en tareas complejas.
- Requiere el plugin propietario `aleph-alpha-inference` para servirse en vLLM, lo que anade una dependencia especifica del proveedor.
- La licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion por la naturaleza experimental del modelo.
- El corte de conocimiento implicito es el 18 de junio de 2026, por lo que no cubre informacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Checkpoint SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- Version GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Bienenelfe 1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/blob/main/RESPONSIBLE_USE.md
- Blog: https://aleph-alpha.com/en/blog/bienenelfe-mini/
- Informe tecnico: https://aleph-alpha.com/downloads/bienenelfe_mini_-_tech_report.pdf
- Repositorio del plugin de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Codigo de practicas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
