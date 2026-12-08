# ArthurCU123/Qwen3-8B-OntoRL

## Resumen

Qwen3-8B-OntoRL es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario ArthurCU123 en Hugging Face. Su funcion no es la generacion de texto conversacional generica, sino la construccion de almacenes de conocimiento tipados por ontologia a partir de secciones de libros de texto: convierte un fragmento de texto en una secuencia de unidades de conocimiento enlazadas en grafo, cada una con una cita de pagina exacta y una cita textual verificable de forma determinista.

El adaptador se entrena con OntoRL, un marco de aprendizaje por refuerzo que emplea verificadores deterministas (comprobaciones SHACL y programaticas) como funcion de recompensa, en lugar de un modelo de recompensa neuronal o un juez LLM. Cada 10 pasos de optimizacion se reajustan los pesos de recompensa hacia las capacidades con mayor carencia empirica, lo que evita el colapso hacia almacenes dominados por un unico tipo de unidad.

El modelo es relevante porque aborda un problema practico en la construccion de bases de conocimiento verificables: la trazabilidad. Frente a enfoques como GraphRAG, el adaptador produce unidades con una mediana de 56 caracteres de span de verificacion, lo que permite auditar cada afirmacion contra el texto fuente. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador (unos 349 MB en bf16), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; r=32, alpha=64, dropout 0, todos los modulos lineales |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (ventana de entrenamiento); maximo de finalizacion 14.000 tokens |
| Tipos de cuantizacion | No disponible (pesos del adaptador en bf16; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, bf16, ~349 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8 mil millones de parametros. El entrenamiento usa LoRA con rango 32, alpha 64, dropout 0 y todos los modulos lineales como objetivos. La ventana de contexto durante el entrenamiento es de 40.960 tokens, con un maximo de 14.000 tokens de finalizacion. El muestreo de rollouts emplea temperatura 0,7, top-p 0,8, top-k 20 y parada por bucle de repeticion, servido con dos instancias de vLLM en paralelo de datos.

El algoritmo de RL es Dr. GRPO con beta=0,0 y sin escalado por desviacion estandar de recompensa, con tamano de grupo G=8, learning rate 2e-5, warmup de 10 pasos y decaimiento coseno hasta 0,1x, durante 300 pasos. La recompensa es un verificador determinista de siete capacidades mapeado al intervalo [0,1]; no se usa ningun modelo de recompensa neuronal ni juez LLM en el entrenamiento. Cada 10 pasos se recalculan los pesos de recompensa con una formula adaptativa (w_min=0,05, alpha=1,0, ventana de 64 rollouts) que prioriza las capacidades con menor rendimiento medio. El entrenamiento se inicializa desde un checkpoint de warm-up de 70 pasos con pesos fijos. Se ejecuto en 4 GPU NVIDIA RTX 5880 Ada (48 GB) durante aproximadamente 42 horas.

La innovacion clave es el reajuste adaptativo de pesos: segun la model card, el entrenamiento con pesos fijos colapsa en un almacen dominado por el tipo `Fact` (87,4% y 1,84 tipos efectivos), mientras que el reajuste adaptativo preserva diversidad estructural similar a la de un profesor (40,7% `Principle`, 5,16 tipos efectivos).

## Capacidades

- Generacion de unidades de conocimiento tipadas por ontologia a partir de texto de libros de texto, con diez tipos de unidad permitidos.
- Enlace en grafo de las unidades generadas, con indexado contra las unidades existentes del capitulo.
- Citacion exacta de pagina y cita textual verificable de forma determinista contra la fuente.
- Generacion en una sola pasada de secuencias largas (hasta 14.000 tokens de finalizacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el modo thinking se desactiva para esta tarea.
- Capacidades multilingues limitadas a chino e ingles.
- Verificabilidad determinista mediante el scorer del repositorio (siete capacidades, puntuacion global y por capacidad).
- Capacidad especial: construccion de almacenes de conocimiento con diversidad estructural controlada mediante pesos de recompensa adaptativos.

## Casos de uso

- Construccion de bases de conocimiento verificables a partir de manuales tecnicos: el adaptador convierte cada seccion en unidades con cita de pagina y cita textual, lo que permite auditar cada afirmacion contra el documento original sin intervencion manual.
- Generacion de material educativo estructurado: a partir de secciones de libros de texto en chino o ingles, produce principios, definiciones y hechos enlazados en grafo, adecuado para plataformas de aprendizaje que necesitan contenido trazable.
- Documentacion cientifica en ciencia de materiales: el adaptador esta etiquetado para ese dominio y puede extraer relaciones tipadas de secciones tecnicas manteniendo la referencia exacta al pasaje fuente.
- Alimentacion de pipelines RAG con conocimiento estructurado: las unidades enlazadas en grafo y con verificacion determinista sirven como capa de conocimiento previa a la recuperacion, reduciendo el span necesario para verificar cada respuesta.
- Auditoria de contenido generado: el scorer del repositorio permite puntuar cada unidad emitida (global y por capacidad) y descartar automaticamente las que no superan el umbral de verificacion.
- Construccion de ontologias de dominio: el modelo respeta diez tipos de unidad configurables mediante el prompt de sistema, lo que permite adaptar el esquema a un dominio concreto sin reentrenar.
- Procesamiento por lotes de corpus documentales: con contexto de 40.960 tokens y finalizacion de hasta 14.000 tokens, puede procesar secciones extensas en una sola pasada, con despliegue multi-instancia via vLLM.

## Benchmarks y rendimiento

Resultados sobre un libro de texto estrictamente reservado (78 secciones), segun la model card:

| Metrica | Qwen3-8B-OntoRL | Qwen3-8B + SFT | GRPO con pesos fijos |
|---|---|---|---|
| Puntuacion global calibrada | 0,905 | 0,777 | 0,874 |
| A3 grounding textual | 0,866 | 0,660 | 0,696 |
| A7 cobertura calibrada | 0,885 | 0,865 | 0,924 |
| Unidades validas | 93,0% | 83,9% | 89,9% |
| Truncamientos | 0 / 78 | 1 / 78 | 1 / 78 |

Comparacion adicional reportada: a la misma escala de constructor Qwen3-8B, el almacen generado por este adaptador alcanza un 85,3% de fidelidad con doble juez y un span de verificacion mediano de 56 caracteres, lo que la model card describe como 46 veces mas corto y 58,0 puntos porcentuales mas fiel que Microsoft GraphRAG construido con Qwen3-8B.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade unos 349 MB en bf16 sobre el modelo base; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB, y en cuantizacion de 4 bits alrededor de 5-6 GB (estimacion general para un modelo de 8B, no confirmada en la informacion disponible).
- GPU recomendadas: el entrenamiento se realizo en 4 x NVIDIA RTX 5880 Ada (48 GB). Para inferencia, una GPU con 16-24 GB es suficiente con el modelo base en bf16 o cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4090) con el modelo base en bf16, o en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32 --lora-modules  --max-model-len 32768`), o transformers + PEFT cargando el adaptador sobre el modelo base. Otros motores no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-OntoRL | 8B (base) + LoRA r=32 | 40.960 tokens | Construccion de conocimiento ontologico con RL verificable | MIT | Hugging Face (45 descargas) |
| Qwen3-8B + SFT | 8B | No disponible | Ajuste supervisado para la misma tarea | Segun Qwen3 | Referencia interna del paper |
| GRPO con pesos fijos | 8B | No disponible | RL con recompensa verificable y pesos estaticos | No disponible | Referencia interna del paper |
| Microsoft GraphRAG con Qwen3-8B | 8B | No disponible | Construccion de grafo de conocimiento via RAG | No disponible | Referencia comparativa en la model card |

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (construccion de unidades de conocimiento ontologico) y no debe usarse como modelo conversacional general.
- Idiomas limitados a chino e ingles; no se reporta soporte para castellano.
- Requiere el prompt de compilacion VeriWiki (`src/cwc/prompt_v2.py`) con el marcador `【第N页】` antes de cada parrafo y el indice de unidades existentes del capitulo; fuera de ese formato el rendimiento no esta garantizado.
- El modo thinking debe desactivarse para esta tarea; activarlo solo si se adapta el modelo a un contexto de razonamiento.
- Riesgo de alucinacion: aunque el diseno busca la verificabilidad determinista, la model card reporta un 93,0% de unidades validas, lo que implica que aproximadamente un 7% puede no pasar la verificacion y debe filtrarse con el scorer.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT, lo que permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe respetarse adicionalmente.
- El repositorio solo contiene los pesos del adaptador; es imprescindible descargar el modelo base Qwen/Qwen3-8B por separado.
- Modelo con muy poca adopcion (45 descargas, 0 likes) y sin validacion independiente conocida; los benchmarks proceden unicamente de la model card del autor.
- Los resultados de benchmarks se limitan a un unico libro de texto reservado de 78 secciones; la generalizacion a otros dominios no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ArthurCU123/Qwen3-8B-OntoRL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo (VeriWiki): https://github.com/ZhangZilong0618/VeriWiki
- Prompt de compilacion: https://github.com/ZhangZilong0618/VeriWiki/blob/main/src/cwc/prompt_v2.py
- Licencia del repositorio: https://github.com/ZhangZilong0618/VeriWiki/blob/main/LICENSE
- Revista (Information Sciences): https://www.sciencedirect.com/journal/information-sciences
