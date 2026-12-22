# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_6ecc4d27

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_6ecc4d27 es un checkpoint de un modelo de lenguaje quimico de tipo causal (text-generation) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Emplea una arquitectura basada en Qwen3 con parametrizacion muP (maximal-update parameterization) y un tamano efectivo muy reducido: los metadatos del Hub registran 528.512 parametros totales, con una anchura de modelo (`d_model`) de 64.

El modelo forma parte de la familia NovoMolGen, una serie de checkpoints preentrenados para tareas de quimica computacional (generacion molecular, modelado de lenguaje sobre SMILES). Su relevancia practica reside en que es un modelo extremadamente ligero, pensado para experimentacion rapida y despliegue en entornos con recursos minimos, y en que ilustra el uso de muP para transferir hiperparametros entre anchuras.

Un detalle critico documentado por el autor: el checkpoint se entreno bajo muP con anchura base `d_base = 384`, por lo que la lectura de logits debe escalarse con `logit_mult = 384 / d_model = 6`. No debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, ya que la temperatura efectiva seria incorrecta. Se recomienda cargar mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3, con parametrizacion muP (maximal-update parameterization) |
| Parametros totales | 528.512 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tamano del repo es 0.0 GB) |
| Idiomas soportados | no disponible (dominio: SMILES / lenguaje quimico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer causal con atencion, segun el tag `qwen3` y `library_name: transformers`) pero instanciada a una anchura muy pequena: `d_model = 64`, con 528.512 parametros totales. La innovacion tecnica destacable es el uso de muP: el entrenamiento se realizo con anchura base `d_base = 384`, de modo que los hiperparametros (learning rate, inicializacion, escalado de logits) son transferibles entre anchuras. El readout de logits debe multiplicarse por `384 / d_model = 6` en este checkpoint; el helper `load_novomolgen` aplica este escalado mediante un hook.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint sugiere entrenamiento sobre representaciones SMILES (tag `smiles`), y el sufijo `gpe` y el hash `6ecc4d27` corresponden a identificadores internos del experimento. El tag `novomolgen` y el uso de `src.utils.runtime` indican que el modelo se distribuye junto con un codigo de runtime propio del autor.

## Capacidades

- Generacion de texto en el dominio del lenguaje quimico: produccion de cadenas SMILES que representan moleculas.
- Modelado de lenguaje causal autorregresivo sobre secuencias SMILES.
- Compatibilidad con la libreria `transformers` y con `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de carga mediante el helper `load_novomolgen` del repositorio del autor, que gestiona el escalado muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles (el dominio es notacion SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo muestrea SMILES validos que pueden filtrarse por propiedades quimicas (Lipinski, QED) en un pipeline de cribado virtual, aprovechando su tamano minimo para generar grandes lotes rapidamente.
- Aumento de datos para quimioinformatica: generar variantes de SMILES para entrenar o validar modelos de prediccion de propiedades, con coste computacional despreciable.
- Experimentacion con muP: servir como caso de estudio reproducible para validar tecnicas de transferencia de hiperparametros entre anchuras de modelo en un dominio concreto.
- Prototipado rapido en entornos sin GPU: con 528.512 parametros, el modelo cabe en CPU y permite iterar sobre pipelines de generacion molecular sin infraestructura dedicada.
- Educacion e investigacion: ejemplo didactico de modelo de lenguaje de dominio especifico con runtime propio (`load_novomolgen`) y requisito de escalado de logits.
- Integracion en servicios TGI: al ser compatible con `text-generation-inference` y endpoints, puede desplegarse como microservicio de generacion de SMILES dentro de una plataforma quimica mayor.
- Baseline para comparativas: referencia ligera frente a modelos quimicos de mayor tamano para medir el impacto de la escala en la validez de los SMILES generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (528.512 parametros, ~2 MB de pesos); en la practica, el consumo lo determina el runtime y el tamano de lote, no el modelo.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en todas las GPU modernas, y tambien en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen`, `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia estara dominada por el overhead del runtime y la longitud de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_gpe_6ecc4d27 | 528.512 | no disponible | SMILES / quimica | apache-2.0 | Hugging Face (bisectgroup) |
| Modelos quimicos comparables de la familia NovoMolGen | no disponible | no disponible | SMILES / quimica | apache-2.0 (segun este checkpoint) | Hugging Face (bisectgroup) |
| Alternativas generalistas de generacion molecular | no disponible | no disponible | quimica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; es imprescindible validar con RDKit u otro parser antes de usar en produccion.
- Escalado muP obligatorio: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model = 6` produce una temperatura efectiva incorrecta; debe usarse `load_novomolgen`.
- Dependencia de codigo externo: el ejemplo de carga importa `src.utils.runtime`, que no forma parte del repo de pesos; es necesario disponer del repositorio del autor.
- Contexto maximo no documentado: se desconoce la longitud de contexto soportada, lo que limita el diseno de prompts largos o generacion de moleculas grandes.
- Idiomas no disponibles: no hay informacion sobre soporte multilingue; el modelo esta orientado a notacion SMILES.
- Licencia apache-2.0: permite uso comercial con atribucion y sin garantias; no obstante, el autor no documenta restricciones adicionales ni condiciones de uso responsable.
- Tamano minimo: con 528.512 parametros, la calidad y diversidad de las moleculas generadas sera limitada; no es adecuado como generador principal de alta fidelidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_6ecc4d27
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
