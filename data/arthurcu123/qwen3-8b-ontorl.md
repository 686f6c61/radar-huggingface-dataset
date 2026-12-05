# ArthurCU123/Qwen3-8B-OntoRL

## Resumen

Qwen3-8B-OntoRL es un adaptador LoRA desarrollado por ArthurCU123 sobre el modelo base Qwen/Qwen3-8B, entrenado mediante el marco OntoRL, un enfoque de aprendizaje por refuerzo adaptativo multi-capacidad. Su función es convertir una sección de un libro de texto en unidades de conocimiento tipadas por ontología y enlazadas en grafo, en una sola pasada. Cada unidad incluye una cita de página exacta y una cita literal verificable por un programa determinista, lo que resuelve el problema de la falta de trazabilidad y fidelidad de las bases de conocimiento construidas con LLM (frente a alternativas como GraphRAG de Microsoft, con la que se compara directamente).

La relevancia del modelo radica en el uso de recompensas verificables: en lugar de un modelo de recompensa neuronal, emplea comprobaciones deterministas SHACL y programáticas como señal de recompensa, con reasignación adaptativa de pesos hacia las capacidades con mayores carencias empíricas cada 10 pasos de optimización. En un libro de texto reservado estrictamente para evaluación (78 secciones), alcanza una puntuación global calibrada de 0,905, superando tanto al SFT (0,777) como al GRPO de peso fijo (0,874). El adaptador pesa unos 349 MB en bf16, se distribuye bajo licencia MIT y soporta chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B, transformer causal denso |
| Parametros totales | no disponible (base: ~8B, Qwen3-8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens (ventana de entrenamiento); 32.768 en despliegue vLLM documentado |
| Tipos de cuantizacion | no disponible (pesos del adaptador en bf16) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, ~349 MB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer causal denso de unos 8.000 millones de parametros, al que se le aplica un adaptador LoRA con rango r=32, alpha=64, dropout 0 y todos los modulos lineales como objetivos. El entrenamiento emplea Dr. GRPO con beta=0.0 y sin escalado por desviacion estandar de la recompensa, con tamano de grupo G=8, tasa de aprendizaje 2×10⁻⁵, 10 pasos de calentamiento y decaimiento coseno hasta 0,1×, durante 300 pasos (inicializados desde un checkpoint de calentamiento de 70 pasos con peso fijo). La inferencia de rollouts se realiza con 2 servidores vLLM en paralelo de datos, con muestreo T=0.7, top-p 0.8, top-k 20 y parada por bucle de repeticion. El hardware de entrenamiento fue 4× NVIDIA RTX 5880 Ada (48 GB) durante unas 42 horas.

La innovacion central es OntoRL: la recompensa es un verificador determinista de siete capacidades mapeado al intervalo [0, 1], sin modelo de recompensa neuronal ni jueces LLM en ningun punto del entrenamiento. Ademas, los pesos de recompensa se reasignan cada 10 pasos segun la formula w_k(t) = max(w_min, (1−Ā_k(t))^α / Σ_j (1−Ā_j(t))^α), con w_min=0.05, alpha=1.0 y una ventana de 64 rollouts. Esto evita el colapso estructural observado en el entrenamiento de peso fijo (87.4% de unidades tipo Fact y 1.84 tipos efectivos), preservando diversidad tipo-profesor (40.7% de tipo Principle y 5.16 tipos efectivos). No se ha publicado informacion sobre el numero de tokens del dataset de entrenamiento ni su composicion detallada (se describe como dataset custom).

## Capacidades

- Generacion de unidades de conocimiento tipadas por ontologia: emite unidades de diez tipos permitidos, enlazadas en grafo, a partir de secciones de libros de texto.
- Citacion verificable: cada unidad lleva cita de pagina exacta y cita literal (verbatim) comprovable por un verificador determinista (SHACL y comprobaciones programaticas).
- Generacion en una sola pasada de hasta 14.000 tokens de completacion sin truncamientos (0 truncamientos reportados en el conjunto de evaluacion).
- Salida estructurada validable: el 93.0% de las unidades emitidas son validas segun el verificador.
- Soporte conversacional mediante chat template (heredado de Qwen3), con etiquetas think deshabilitadas para esta tarea y habilitables si se adapta a razonamiento.
- Multilingue en chino e ingles (el prompt de compilacion VeriWiki usa marcadores de pagina en chino, lo que indica soporte primario de textos en ambos idiomas).
- No se ha documentado soporte de tool calling, vision, audio ni capacidades agenticas multi-paso mas alla del flujo de compilacion VeriWiki.

## Casos de uso

- Compilacion de wikis tecnicas verificables: dado un capitulo de libro de texto, el modelo genera una base de conocimiento grafo-tipeada con citas literales, integrable en el pipeline VeriWiki para construir repositorios educativos auditables.
- Generacion aumentada por recuperacion (RAG) de alta fidelidad: los almacenes de conocimiento construidos alcanzan 85.3% de fidelidad con jueces duales y un intervalo de verificacion mediano de 56 caracteres, muy inferior al de GraphRAG, lo que reduce el coste de verificacion en pipelines RAG.
- Indexacion de material academico en chino e ingles: universidades o plataformas educativas pueden convertir secciones de manuales en unidades estructuradas manteniendo trazabilidad pagina a pagina.
- Auditoria y control de calidad de contenido: el verificador determinista incluido en el repositorio permite validar automaticamente cada unidad generada, util en procesos editoriales con requisitos de citacion estrictos.
- Investigacion en RL con recompensas verificables: el marco OntoRL (Dr. GRPO con reasignacion adaptativa de pesos) sirve como referencia reproducible para estudiar entrenamiento sin modelos de recompensa neuronales en dominios estructurados.
- Ciencia de materiales y educacion STEM: los tags del modelo indican aplicacion en materials-science y education, por ejemplo para estructurar temarios de asignaturas tecnicas en grafos consultables.
- Procesamiento por lotes de documentos tecnicos: con vLLM y LoRA habilitado, puede desplegarse como servicio para compilar grandes volumenes de secciones de texto de forma paralela.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre un libro de texto reservado estrictamente para evaluacion (78 secciones):

| Metrica | Qwen3-8B-OntoRL | Qwen3-8B + SFT | GRPO peso fijo |
|---|:---:|:---:|:---:|
| Puntuacion global calibrada | 0.905 | 0.777 | 0.874 |
| A3 grounding literal | 0.866 | 0.655 | 0.696 |
| A7 cobertura calibrada | 0.885 | 0.749 | 0.771 |
| Unidades validas | 93.0% | no disponible | no disponible |
| Truncamientos | 0 | no disponible | no disponible |

Comparativa frente a Microsoft GraphRAG (ambos construidos con Qwen3-8B): fidelidad dual-judge de 85.3% frente a 27.3 puntos menos (58.0 puntos porcentuales de ventaja) y un intervalo de verificacion mediano de 56 caracteres, 46 veces mas corto. No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El adaptador pesa ~349 MB en bf16; el requisito dominante es el modelo base Qwen3-8B en bf16, que ocupa ~16 GB de VRAM.
- VRAM estimada para inferencia: ~18-20 GB con el adaptador cargado y contexto de 32.768 tokens; mas margen para completaciones de hasta 14.000 tokens.
- Cabe en una GPU consumer de gama alta: RTX 4090 (24 GB) o RTX 5880 Ada (48 GB) son suficientes; tambien A100 (40/80 GB) o H100 para despliegues con mayor concurrencia.
- Despliegue documentado con vLLM usando `--enable-lora --max-lora-rank 32` y `--max-model-len 32768`; teoricamente compatible con PEFT/transformers, llama.cpp (requiriendo conversion del base a GGUF) y Ollama, aunque no documentado.
- El propio entrenamiento se realizo en 4× RTX 5880 Ada (48 GB) en ~42 h, referencia util para quien quiera reproducir el entrenamiento a escala similar.
- No se han publicado cifras de latencia ni throughput; al ser un modelo denso de 8B con vLLM, se esperan tasas tipicas de esa clase de hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Recompensa | Licencia |
|---|---|---|---|---|---|
| Qwen3-8B-OntoRL | LoRA sobre Qwen3-8B | ~8B (base) | 40.960 | Verificador determinista (SHACL) | MIT |
| Qwen3-8B + SFT (mismo estudio) | modelo completo ajustado | ~8B | 40.960 | no aplicable (SFT) | Apache 2.0 (base) |
| GRPO peso fijo (mismo estudio) | LoRA sobre Qwen3-8B | ~8B | 40.960 | verificador, pesos fijos | no disponible |
| Microsoft GraphRAG + Qwen3-8B | pipeline de extraccion | ~8B | 32.768 | no aplicable | no disponible |

Qwen3-8B-OntoRL supera a las alternativas de su mismo estudio en puntuacion global (0.905 frente a 0.777 y 0.874) y en grounding literal (0.866 frente a 0.655 y 0.696), y frente a GraphRAG ofrece fidelidad muy superior con intervalos de verificacion 46 veces mas cortos.

## Limitaciones y advertencias

- Es un adaptador LoRA especializado: requiere cargarlo sobre Qwen/Qwen3-8B con PEFT o vLLM con LoRA habilitado; no funciona como modelo independiente.
- Esta orientado a un formato de entrada muy especifico (el prompt de compilacion VeriWiki con marcadores de pagina y el indice de unidades existentes); fuera de ese esquema su comportamiento no esta documentado y probablemente degrade.
- El pensamiento extendido esta deshabilitado para esta tarea; habilitar etiquetas think solo tiene sentido si se adapta a un escenario de razonamiento, segun el propio autor.
- No se han publicado evaluaciones de sesgo, riesgo de alucinacion fuera del dominio de libros de texto, ni benchmarks genericos; la fidelidad reportada aplica al verificador determinista del proyecto, no a uso conversacional libre.
- Soporte linguistico limitado a chino e ingles segun la model card; no hay garantias para otros idiomas.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, y la model card esta truncada en la seccion de uso previsto, por lo que conviene verificar el estado del proyecto en GitHub antes de uso en produccion.
- Licencia MIT del adaptador, sin restricciones de uso comercial conocidas; la licencia del modelo base Qwen3-8B (Apache 2.0) aplica al modelo completo.
- Contexto de entrenamiento de 40.960 tokens pero despliegue documentado a 32.768; completaciones de hasta 14.000 tokens requieren dimensionar bien la VRAM de KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurCU123/Qwen3-8B-OntoRL
- Repositorio de codigo VeriWiki (GitHub): https://github.com/ZhangZilong0618/VeriWiki
- Prompt de compilacion VeriWiki: https://github.com/ZhangZilong0618/VeriWiki/blob/main/src/cwc/prompt_v2.py
- Licencia del proyecto: https://github.com/ZhangZilong0618/VeriWiki/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Publicacion de referencia en Information Sciences (Elsevier): https://www.sciencedirect.com/journal/information-sciences
