# IndexTeam/Index-Echo-S2ST-2B-FP4

## Resumen

Index-Echo-S2ST-2B-FP4 es la cuantizacion oficial NVFP4 (W4A4) del modelo Index-Echo-S2ST-2B v4.1, un sistema de traduccion de voz a voz (speech-to-speech translation, S2ST) desarrollado por bilibili dentro de la familia Index-Echo. El modelo resuelve el problema de doblar audio hablado entre idiomas preservando la cadencia y la naturalidad de la voz, combinando una torre de audio, un conector multimodal, un backbone LLM de texto y componentes de sintesis de voz en un unico pipeline (`modeling_dubbing.py`).

La version v4.1 amplia el traductor multilingue y cubre doce direcciones: entrada en chino, japones o ingles, con doblaje a ingles, espanol, japones, coreano o chino. Esta variante FP4 solo cuantiza el backbone LLM de texto (`stlm_llm/`) a NVFP4 con escalas por grupo de 16 en pesos y escalas globales calibradas por tensor en activaciones, mientras que la torre de audio, el conector, `lm_head`, embeddings y todos los modulos de sintesis de voz permanecen en BF16.

La relevancia de esta publicacion es practica: reduce el peso del backbone a 4 bits manteniendo el resto del pipeline intacto, lo que permite desplegar el sistema completo en GPUs NVIDIA Blackwell (SM100+, B200 o RTX 50) con aceleracion FP4 nativa y en GPUs anteriores con dequantizacion solo de pesos. La licencia es Apache 2.0 y el checkpoint es compatible con vLLM mediante `quantization="compressed-tensors"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline S2ST: torre de audio + conector + backbone LLM de texto con atencion lineal hibrida + sintesis de voz; backbone cuantizado a NVFP4 |
| Parametros totales | 2B (segun nombre del modelo base; no se detalla el desglose por componente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4): pesos FP4 con escalas por grupo de 16, activaciones FP4 con escalas globales por tensor calibradas; resto del pipeline en BF16 |
| Idiomas soportados | Entrada: chino, japones, ingles. Salida de doblaje: ingles, espanol, japones, coreano, chino (12 direcciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors `nvfp4-pack-quantized`; tambien se distribuye ONNX en el repo |

## Arquitectura y entrenamiento

El modelo base Index-Echo-S2ST-2B v4.1 es un sistema de traduccion de voz a voz compuesto por varios modulos encadenados: una torre de audio que procesa la senal de entrada, un conector que proyecta las representaciones acusticas al espacio del LLM, un backbone LLM de texto (`stlm_llm/`) que realiza la traduccion y un conjunto de componentes de sintesis de voz que genera el audio doblado. El backbone emplea proyecciones de atencion lineal hibridas, que el proceso de cuantizacion excluye explicitamente de la conversion a FP4.

Esta variante FP4 se genero con llm-compressor aplicando el esquema NVFP4 a todas las capas `Linear` del backbone de texto, calibrado sobre un corpus bilingue de traduccion de tamano reducido. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del pipeline de sintesis mas alla de su existencia.

## Capacidades

- Traduccion de voz a voz en doce direcciones entre chino, japones, ingles, espanol y coreano.
- Doblaje con preservacion de la senal acustica de entrada procesada por la torre de audio.
- Traduccion de voz a texto como paso intermedio del backbone LLM.
- Procesamiento multilingue de audio en los idiomas de entrada indicados.
- Integracion con vLLM y transformers mediante compressed-tensors.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Doblaje automatico de contenido audiovisual: el pipeline completo permite tomar audio en chino, japones o ingles y generar una pista doblada en espanol, japones, coreano o chino, util para localizacion de videos y cursos.
- Traduccion simultanea en reuniones internacionales: la combinacion de torre de audio y backbone LLM permite procesar intervenciones habladas y emitir voz traducida, con la ventaja de que el backbone FP4 reduce el consumo de VRAM en servidores Blackwell.
- Subtitulado y transcripcion traducida: el backbone de texto puede emplearse para generar la transcripcion traducida que acompana al audio, reutilizando el mismo checkpoint.
- Investigacion en cuantizacion de pipelines multimodales: al mantener audio, conector y sintesis en BF16 y cuantizar solo el LLM, sirve como caso de estudio controlado del impacto de NVFP4 en un sistema S2ST completo (perplejidad de 10,1671 a 11,1610, +9,78%).
- Despliegue en estaciones con RTX 50: la aceleracion FP4 nativa en SM100 permite ejecutar el pipeline en GPUs de consumo de nueva generacion, adecuado para prototipos y demos locales.
- Servicio de atencion al cliente con voz: integrado en un backend vLLM, puede doblar respuestas habladas de agentes a varios idiomas, aunque no se documentan capacidades de dialogo multi-turno ni de tool calling.

## Benchmarks y rendimiento

Unicamente se publican metricas de consistencia frente al checkpoint BF16 original (decodificacion greedy, ejecucion de referencia en CPU con capas lineales de pesos de-cuantizados):

| Metrica | BF16 | FP4 | Delta |
|---|---:|---:|---:|
| Perplejidad (corpus fijo) | 10,1671 | 11,1610 | +9,78% |
| Generacion zh->en identica | - | - | si |
| Generacion en->zh identica | - | - | no (semanticamente equivalente) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU de traduccion, MOS de audio) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 31,9 GB e incluye pesos BF16 para audio, conector y sintesis ademas del backbone FP4, por lo que el despliegue completo requiere mas memoria que un LLM de 2B aislado.
- Aceleracion FP4 nativa: requiere GPU NVIDIA Blackwell (SM100+, por ejemplo B200 o RTX 50 series).
- En GPUs anteriores, vLLM cae a dequantizacion solo de pesos: reduce memoria pero no aporta speedup FP4.
- Opciones de despliegue: vLLM con `quantization="compressed-tensors"`, transformers reciente con `compressed-tensors` instalado, y ejecucion de referencia en CPU.
- Latencia y throughput: no disponibles.
- No se confirma que el pipeline completo quepa en una GPU de consumo; solo el backbone cuantizado se beneficia de la reduccion a 4 bits.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de traduccion de voz a voz (parametros, contexto, rendimiento o licencia) que permitan una comparativa rigurosa. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: +9,78% de perplejidad respecto al BF16 y perdida de identidad exacta en la generacion en->zh (aunque semanticamente equivalente).
- Solo se cuantiza el backbone de texto; el resto del pipeline sigue en BF16, por lo que el ahorro de memoria es parcial y el repo pesa 31,9 GB.
- La aceleracion FP4 real exige hardware Blackwell; en GPUs antiguas el beneficio es solo de memoria.
- El proceso de calibracion se realizo sobre un corpus bilingue pequeno, lo que puede limitar la robustez en dominios alejados de ese corpus.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad de audio (MOS) en la informacion disponible.
- Cobertura limitada a doce direcciones entre cinco idiomas; no se especifican otros idiomas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los componentes de sintesis de voz antes de uso comercial.
- No se documentan capacidades de agentes, tool calling ni contexto largo; no asumirlas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IndexTeam/Index-Echo-S2ST-2B-FP4
- Modelo base: https://huggingface.co/IndexTeam/Index-Echo-S2ST-2B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
