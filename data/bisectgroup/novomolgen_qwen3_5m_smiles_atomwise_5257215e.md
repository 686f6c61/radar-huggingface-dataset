# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5257215e

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_5257215e es un checkpoint de modelo de lenguaje químico preentrenado de tipo causal (etiqueta `qwen3`), desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en formato SMILES. Con 4.755.840 parametros totales y una anchura de modelo (`d_model`) de 192, se trata de un modelo extremadamente compacto disenado para tareas de modelado de lenguaje quimico, probablemente con enfoque atom-wise sobre secuencias SMILES.

El checkpoint se entrena bajo la parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que su capa de lectura requiere un multiplicador de logits especifico (`logit_mult = 384 / 192 = 2`) para una inferencia correcta. Este detalle tecnico es critico: usarlo con `AutoModelForCausalLM` sin aplicar el factor de escala produce una temperatura efectiva incorrecta.

Es relevante porque ilustra una tendencia creciente de modelos especializados de dominio (quimica generativa) de tamano muy reducido, entrenados con tecnicas de parametrizacion escalable (muP) que permiten transferir hiperparametros entre anchuras. Su licencia Apache-2.0 facilita su integracion en pipelines de descubrimiento de farmacos o materiales, aunque su adopcion publica es practicamente nula en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (etiqueta `qwen3`) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: SMILES quimico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (`d_model`) | 192 |
| Anchura base muP (`d_base`) | 384 |
| Multiplicador de lectura muP (`logit_mult`) | 2 (384 / 192) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal con la nomenclatura `qwen3`, adaptada a un dominio quimico y a un regimen de parametrizacion muP. La anchura efectiva es `d_model = 192`, mientras que la parametrizacion muP se define respecto a una anchura base `d_base = 384`. Bajo muP, la capa de lectura (readout) debe escalarse por `d_base / d_model`, lo que en este checkpoint equivale a un factor de 2 sobre los logits en bruto. Este esquema permite reutilizar hiperparametros de entrenamiento entre modelos de distinta anchura, algo habitual en familias de modelos pequenos entrenados de forma coordinada.

El nombre del checkpoint indica un enfoque "atomwise" sobre cadenas SMILES, lo que sugiere que el modelado de lenguaje se realiza a nivel de atomo o token atomico dentro de la representacion SMILES. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de representaciones moleculares SMILES.
- Modelado de lenguaje quimico con enfoque atom-wise (tokenizacion orientada a atomos).
- Generacion autoregresiva de cadenas SMILES validas como moleculas candidatas.
- Compatible con la libreria `transformers` y con `text-generation-inference` (tag `text-generation-inference`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio tecnico SMILES).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en lenguaje quimico y su reducido tamano para generar grandes lotes en poco tiempo.
- Aumento de datos quimicos: generar variantes SMILES sinteticas para ampliar datasets de entrenamiento de modelos downstream (prediccion de propiedades, docking, QSAR), controlando la temperatura efectiva mediante el multiplicador muP correcto.
- Filtrado y priorizacion en pipelines de quimica computacional: integrar el modelo como generador previo a un filtro de validez SMILES y reglas de Lipinski, descartando moleculas no validas antes de costosos calculos de docking.
- Exploracion de espacio quimico en investigacion academica: gracias a su licencia Apache-2.0 y a su tamano minimo (4,75 M de parametros), es viable ejecutarlo en CPU o en GPUs de gama baja para experimentos reproducibles de generacion molecular.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado y ligero, sirve como base para ajuste fino en familias quimicas concretas (por ejemplo, inhibidores de cinasas o materiales organicos) con costes de computo muy reducidos.
- Educacion y prototipado de modelos de lenguaje quimico: su simplicidad y el requisito explicito de aplicar el escalado muP lo convierten en un caso de estudio practico para entender parametrizaciones escalables en modelos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,75 M de parametros en fp32 equivalen a ~19 MB de pesos; el repositorio ocupa 0,3 GB por artefactos adicionales). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluidas GPUs integradas.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el escalado muP), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_5257215e | 4,75 M | no disponible | Apache-2.0 | Dominio quimico SMILES, muP |
| Alternativas comparables | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos de lenguaje quimico de ~5 M de parametros) en los datos proporcionados.

## Limitaciones y advertencias

- Requisito critico de inferencia: no muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / 192 = 2`); de lo contrario, la temperatura efectiva de los logits sera incorrecta. Cargar siempre mediante `load_novomolgen`.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del dataset quimico de entrenamiento, no documentado.
- Riesgo de alucinacion: las cadenas SMILES generadas pueden ser quimicamente invalidas; es imprescindible validar con un parser SMILES (por ejemplo, RDKit) antes de su uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural general.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia en produccion.
- Caveat de produccion: con 0 descargas y 0 likes en el Hub, el modelo carece de validacion comunitaria; auditar su calidad y reproducibilidad antes de integrarlo en pipelines criticos.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5257215e
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
