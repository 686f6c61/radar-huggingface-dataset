# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_36ff9eea

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES en notación atomwise. Con 31.928.064 parámetros totales y una anchura de modelo (`d_model`) de 384, se trata de un checkpoint compacto diseñado para tareas de química computacional y drug discovery, no para conversación general.

El modelo se entrena bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite escalar la anchura del modelo sin reajustar hiperparámetros de entrenamiento. El checkpoint se distribuye en formato safetensors y bajo licencia Apache 2.0, lo que facilita su integración en pipelines de investigación y producción.

Su relevancia radica en que ofrece un modelo de lenguaje específico de dominio químico, ligero (0,1 GB de repositorio) y con licencia permisiva, utilizable en generación de moléculas, filtrado de compuestos y tareas de diseño molecular asistido por IA. No obstante, la información pública disponible es muy limitada: no se documentan idiomas soportados, benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal basada en Qwen3, con `d_model = 384` y 31,9 M de parámetros. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, la escala de los logits de salida debe multiplicarse por `logit_mult = 384 / d_model`; para este checkpoint concreto `d_model = 384`, por lo que `logit_mult = 1`. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado.

El entrenamiento se realiza sobre representaciones SMILES en notación atomwise (generación token a token de átomos y enlaces). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el dominio químico: producción de cadenas SMILES válidas representando moléculas.
- Generación de moléculas atomwise: construcción secuencial de átomos y enlaces.
- Modelado de lenguaje causal sobre secuencias químicas.
- Compatibilidad con `text-generation-inference` y endpoints compatibles (según tags del Hub).
- Carga mediante la librería `transformers` y utilidad específica `load_novomolgen`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (dominio SMILES).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de librerías de moléculas candidatas: el modelo puede muestrear secuencias SMILES para construir librerías virtuales de compuestos que después se filtran por propiedades fisicoquímicas o docking, aprovechando su naturaleza generativa específica de dominio.
- Filtrado y priorización en drug discovery: dado un conjunto de SMILES, el modelo puede puntuar secuencias y priorizar candidatos antes de pasar a simulaciones costosas, gracias a su entrenamiento en notación atomwise.
- Aumento de datos para modelos predictivos de propiedades: generar moléculas sintéticas válidas para ampliar datasets de entrenamiento de modelos QSAR o de predicción de toxicidad.
- Diseño molecular condicionado (scaffold hopping): usando prompts con fragmentos SMILES, el modelo puede completar estructuras manteniendo subestructuras relevantes.
- Integración en pipelines de quimioinformática: al cargarse con `transformers` y ser compatible con TGI, puede desplegarse como servicio de generación dentro de flujos automatizados de screening.
- Prototipado académico de modelos muP: por su tamaño reducido y su configuración muP documentada, sirve como referencia para estudiar el escalado de anchura en modelos de dominio específico.
- Generación de SMILES para validación de pipelines de parseo: útil como generador controlado para probar herramientas de RDKit, validadores de valencia y conversores de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,13 GB (31,9 M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,06 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también CPU es viable para inferencia.
- Cabe en GPU consumer: sí, en práctica totalidad de GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado por el autor); `text-generation-inference` (tag `text-generation-inference`); endpoints compatibles del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32m smiles atomwise | 31,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular (p. ej. modelos SMILES tipo ChemGPT, MolGPT) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos equivalentes de generación molecular. Los modelos citados a título orientativo no cuentan con métricas verificadas en esta ficha.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP. En este checkpoint `logit_mult = 1`, pero en anchuras distintas de 384 el modelo producirá temperatura efectiva incorrecta si se omite.
- Carga recomendada: usar `load_novomolgen` para instalar el hook de escalado; la carga manual con `transformers` está desaconsejada por el autor.
- Riesgo de alucinación química: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se requiere validación con RDKit u otras herramientas.
- Sesgos conocidos: no disponibles; el modelo no documenta análisis de sesgos ni de cobertura química.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el dominio es exclusivamente SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor.
- Caveats para producción: la información pública es mínima (0 descargas, 0 likes, sin benchmarks); se recomienda validación exhaustiva antes de uso en producción.
- Fecha de creación: el repositorio aparece creado el 2026-12-15 según metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_36ff9eea
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
