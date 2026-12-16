# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_6c84f24c

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia `qwen3`, desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES. El checkpoint concreto, `NovoMolGen_qwen3_0_5m_smiles_atomwise_6c84f24c`, es una variante de aproximadamente 473.024 parámetros totales (etiquetada como "0_5m" en el identificador), entrenada con representación atomwise sobre SMILES y bajo parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`.

Su relevancia radica en que aplica la arquitectura transformer de Qwen3 al dominio de la química computacional, un nicho donde los modelos de lenguaje específicos permiten generar y explorar espacio químico de forma eficiente con muy pocos parámetros. El checkpoint emplea un `d_model = 64`, lo que exige aplicar un multiplicador de lectura muP de `384/64 = 6` para muestrear correctamente; de lo contrario, la temperatura efectiva de los logits sería incorrecta.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de descubrimiento de fármacos o materiales, siempre que se respete el mecanismo de escalado muP documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrización muP |
| Parametros totales | 473.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (dominio químico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer decoder-only) adaptada al dominio químico mediante la representación atomwise de cadenas SMILES. El identificador indica el uso de SMILES con tokenización atomwise, es decir, cada átomo y enlace se trata como unidad de generación, lo que permite al modelo construir moléculas válidas paso a paso.

El entrenamiento se realizó bajo parametrización muP con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 64`, el multiplicador de lectura es `logit_mult = 384 / 64 = 6`, aplicado sobre los logits crudos (`logits = raw_logits * (384.0 / d_model)`). Esta corrección es crítica: muestrear directamente con `AutoModelForCausalLM` sin el hook de escalado produce una temperatura efectiva incorrecta. El autor recomienda cargar siempre mediante `load_novomolgen`, que instala automáticamente el hook de escalado muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de cadenas SMILES correspondientes a moléculas químicas.
- Modelado de lenguaje autorregresivo sobre representación atomwise de SMILES.
- Exploración y muestreo de espacio químico mediante decodificación autoregresiva.
- Compatible con el ecosistema transformers y text-generation-inference (tags del Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no aplica; el dominio de salida es notación química SMILES.

## Casos de uso

- Generación de librerías de moléculas candidatas: el modelo puede muestrear cientos o miles de SMILES válidos para cribado virtual inicial en proyectos de descubrimiento de fármacos, aprovechando su entrenamiento específico en notación química.
- Aumento de datos para quimioinformática: generar variantes estructurales de moléculas conocidas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploración de espacio químico en diseño generativo: integrar el modelo como generador previo en pipelines de optimización molecular guiada por objetivos, donde un oráculo externo puntúa las moléculas generadas.
- Prototipado educativo e investigación: por su tamaño reducido (473.024 parámetros), es adecuado para experimentos académicos sobre modelos de lenguaje químicos y parametrización muP sin requerir infraestructura pesada.
- Generación condicionada por prefijo: al ser un modelo autorregresivo, permite continuar SMILES parciales para completar fragmentos o decorar scaffolds en estrategias de diseño basado en fragmentos.
- Integración en servicios de inferencia ligeros: su huella mínima permite desplegarlo en contenedores pequeños o entornos con recursos limitados para demos y validaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (473.024 parámetros); en la práctica, unos pocos MB de pesos más el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), text-generation-inference (tag `text-generation-inference` en el Hub); compatibilidad con llama.cpp, Ollama o vLLM no está documentada.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el modelo pertenece a la categoría de modelos de lenguaje químicos de tamaño muy reducido, pero no se han aportado datos de alternativas concretas (parámetros, contexto, rendimiento o licencia) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintácticamente inválidos o moléculas químicamente inestables; se recomienda validación con RDKit u otra herramienta de quimioinformática antes de usar las salidas.
- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6` para `d_model = 64`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen`.
- No hay información publicada sobre sesgos, composición del dataset de entrenamiento ni cobertura del espacio químico.
- Longitud de contexto no documentada; no se debe asumir capacidad para moléculas muy grandes o secuencias SMILES extensas.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de documentación sobre calidad de generación desaconseja su uso en producción sin evaluación previa.
- El identificador incluye "0_5m" pero los metadatos del Hub reportan 473.024 parámetros; conviene verificar el tamaño real antes de planificar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_6c84f24c
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
