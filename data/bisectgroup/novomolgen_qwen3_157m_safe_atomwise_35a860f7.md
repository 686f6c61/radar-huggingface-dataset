# bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_35a860f7

## Resumen

NovoMolGen (`qwen3_157m_safe_atomwise_35a860f7`) es un checkpoint de lenguaje químico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y publicado en Hugging Face bajo licencia Apache 2.0. Con 158.240.256 parámetros y un tamaño de repositorio de 5,7 GB, está orientado a la generación de moléculas mediante representaciones textuales (SMILES o cadenas equivalentes), una tarea dentro del campo del diseño molecular asistido por IA.

El modelo se entrena bajo parameterización muP (maximal-update parameterization) con anchura base `d_base = 384`. Para este checkpoint, con `d_model = 768`, el factor de escala del readout es `logit_mult = 384 / 768 = 0.5`, lo que implica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, so pena de obtener una temperatura efectiva incorrecta. La model card indica explícitamente cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado del readout automáticamente.

Su relevancia radica en ser un checkpoint pequeño (157M) especializado en química, desplegable en GPU de consumo, con la particularidad técnica de requerir el escalado muP en la lectura de logits. La ficha se elabora con la información disponible en el Hub y en la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM, text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del Hub: pipeline `text-generation`, tags `chemistry`, `molecular-generation`, `mup`, `novomolgen`, `endpoints_compatible`, `text-generation-inference`. Tamano del repo: 5,7 GB. Creado el 2026-12-15, actualizado el 2026-12-15. Descargas y likes: 0.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de la familia Qwen3 con 158,24 millones de parametros y `d_model = 768`. El modelo se entrena bajo maximal-update parameterization (muP), una tecnica de escalado de hiperparametros que permite transferir ajustes de learning rate y otras constantes entre anchuras de red. En muP, la capa de readout (logits) debe escalarse por `d_base / d_model`; aqui `d_base = 384`, por lo que el multiplicador es 0,5. La model card advierte de que muestrear con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese factor produce logits con temperatura efectiva incorrecta, y recomienda usar `load_novomolgen` para instalar el hook de escalado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. El sufijo `safe_atomwise` del identificador sugiere un entrenamiento orientado a generacion molecular segura y atomo a atomo, pero la model card no detalla el procedimiento. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto de dominio quimico: produccion de representaciones moleculares (cadenas tipo SMILES) mediante decodificacion autoregresiva.
- Generacion molecular condicionada: el sufijo `safe_atomwise` apunta a generacion atomo a atomo con criterios de seguridad, aunque no se detalla el mecanismo.
- Razonamiento y codigo general: no disponible; el modelo esta especializado en quimica y no se documentan capacidades generales.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los idiomas no estan listados en el Hub.
- Modo thinking, vision o audio: no disponible.
- Integracion con text-generation-inference y endpoints compatibles (segun tags del Hub).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento temprano: el modelo puede muestrear cadenas moleculares validas para cribado virtual inicial, dado su entrenamiento especifico en lenguaje quimico y su tamano reducido que permite generar lotes grandes en una sola GPU.
- Filtrado de seguridad molecular: el sufijo `safe_atomwise` sugiere que el checkpoint incorpora criterios de seguridad en la generacion; se usaria como generador previo a un pipeline de evaluacion de toxicidad o reactividad.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de ADMET.
- Exploracion de espacio quimico en investigacion academica: con 157M parametros y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados.
- Prototipado de pipelines de generacion molecular: integrable via `transformers` y TGI para validar arquitecturas de generacion antes de escalar a modelos mayores.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado pequeno, sirve como base para ajuste fino en familias quimicas concretas con datasets propios.
- Generacion atomo a atomo en entornos interactivos: su tamano permite inferencia de baja latencia en GPU de consumo para herramientas de diseno asistido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 158,24M parametros, en FP16/BF16 los pesos ocupan aproximadamente 0,32 GB; en FP32, unos 0,63 GB. El repo pesa 5,7 GB, lo que sugiere que incluye mas de un formato o ficheros adicionales, pero la VRAM de inferencia con un solo checkpoint en precision media ronda 0,3-0,7 GB mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (via `load_novomolgen`, obligatorio por el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de generacion molecular de tamano similar, pero no se aportan cifras verificables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157M (este) | 158,24M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce logits con temperatura efectiva incorrecta. Es imprescindible cargar via `load_novomolgen`.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos.
- Riesgo de alucinacion: como modelo generativo de cadenas moleculares, puede producir moleculas invalidas o quimicamente inestables; no se documenta tasa de validez.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada; los idiomas no estan listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: descargas y likes en 0 en el momento de la consulta; el modelo es muy reciente (creado y actualizado el 2026-12-15) y carece de validacion comunitaria. La documentacion es minima y no incluye detalles de entrenamiento, dataset ni evaluacion.
- Dependencia de codigo externo: la carga requiere `src.utils.runtime` (`download_revision`, `load_novomolgen`), que no forma parte del repositorio estandar de `transformers`; hay que verificar su disponibilidad y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_35a860f7
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
