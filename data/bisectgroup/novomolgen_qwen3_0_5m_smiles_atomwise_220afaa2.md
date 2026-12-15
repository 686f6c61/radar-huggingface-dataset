# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_220afaa2

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_220afaa2 es un checkpoint preentrenado de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con apenas 473.024 parametros totales y una anchura de modelo (`d_model`) de 64, disenado especificamente para la generacion de moleculas representadas como cadenas SMILES en modalidad atomwise.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / 64 = 6`) para obtener logits con la temperatura efectiva correcta. No debe muestrearse directamente con `AutoModelForCausalLM` sin este ajuste; la carga debe realizarse mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado.

Su relevancia radica en ser un modelo extremadamente compacto (menos de 500.000 parametros) para generacion molecular, pensado para experimentacion, investigacion en quimica computacional y despliegue en entornos con recursos muy limitados. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation), entrenado con muP (`d_base = 384`) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible (dominio quimico, cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen3 orientada a generacion de texto autoregresiva, aplicada al dominio de la quimica mediante la representacion de moleculas en formato SMILES. La anchura del modelo es `d_model = 64`, muy por debajo de la anchura base de muP (`d_base = 384`), lo que implica que la temperatura efectiva de los logits debe corregirse con un factor de 6.

El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de parametrizacion que permite transferir hiperparametros optimos entre anchuras de modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que es un checkpoint preentrenado de NovoMolGen en modalidad `smiles_atomwise`.

## Capacidades

- Generacion de moleculas en formato SMILES (modalidad atomwise).
- Generacion de texto autoregresiva mediante la libreria `transformers`.
- Integracion con text-generation-inference y endpoints compatibles.
- Capacidad de muestreo condicionado por prompt (no se detalla el esquema de condicionamiento).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, vision, audio ni modo thinking.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede generar cadenas SMILES validas para su posterior evaluacion con dockings o filtros ADMET, aprovechando su tamano minimo para generar grandes lotes en CPU.
- Experimentacion academica en modelos de lenguaje quimico: con 473.024 parametros y licencia Apache 2.0, es adecuado como linea base reproducible en estudios sobre muP, scaling laws o generacion molecular.
- Prototipado rapido de pipelines de diseno molecular: su reducido tamano permite iterar en segundos sobre configuraciones de muestreo y prompts sin necesidad de GPU de gama alta.
- Educacion y docencia en quimica computacional: sirve para ilustrar el uso de transformers en dominios cientificos y la aplicacion de muP en modelos de juguete.
- Pruebas de integracion con `load_novomolgen`: util para validar el hook de escalado muP antes de desplegar checkpoints mayores de la misma familia.
- Generacion de datasets sinteticos de SMILES para aumentacion de datos en tareas de clasificacion o regresion molecular.
- Despliegue en entornos edge o sin GPU: al caber en memoria de cualquier dispositivo, permite inferencia local en portatiles o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (473.024 parametros en safetensors); el overhead de PyTorch domina el consumo.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU y en CPU sin problemas.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference y endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_atomwise_220afaa2 | 473.024 | no disponible | Apache 2.0 | Modelo quimico minimo, muP, requiere `load_novomolgen` |
| Otros checkpoints NovoMolGen (misma familia) | no disponible | no disponible | Apache 2.0 | Misma metodologia muP; anchuras mayores |
| Modelos de lenguaje quimico genericos (p. ej. ChemGPT, MolT5) | orden de millones a cientos de millones | no disponible | variable | No comparables directamente por tamano y tarea |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear directamente con `AutoModelForCausalLM` produce logits con temperatura efectiva incorrecta (`logit_mult = 6` para `d_model = 64`). Es imprescindible cargar con `load_novomolgen`.
- Tamano extremadamente reducido (473.024 parametros): la calidad y validez quimica de las moleculas generadas sera limitada; no apto para produccion sin validacion posterior.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion elevado en cadenas SMILES invalidas o quimicamente improbables.
- Longitud de contexto no disponible; no se garantiza manejo de prompts largos.
- Idiomas soportados no disponibles; el dominio es exclusivamente quimico (SMILES).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias.
- Dependencia de codigo externo (`src.utils.runtime`) no incluido en el repositorio de Hugging Face, lo que complica la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_220afaa2
