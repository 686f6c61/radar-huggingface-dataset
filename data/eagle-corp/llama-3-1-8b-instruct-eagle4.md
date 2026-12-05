# EAGLE-Corp/Llama-3.1-8B-Instruct-EAGLE4

## Resumen

EAGLE-Corp/Llama-3.1-8B-Instruct-EAGLE4 es un modelo borrador (draft model) de decodificacion especulativa perteneciente a la familia EAGLE-4, disenado especificamente para acelerar la inferencia del modelo objetivo Llama-3.1-8B-Instruct. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, manteniendo la distribucion de salida original gracias al mecanismo de verificacion especulativa. Por tanto, no debe emplearse como generador de texto independiente.

El checkpoint, publicado por EAGLE-Corp, contiene aproximadamente 962 millones de parametros en formato safetensors (1,9 GB de repositorio) y se distribuye bajo una licencia propia denominada "eagle-4", con la advertencia de que el uso del modelo objetivo subyacente queda sujeto a la Llama 3.1 Community License de Meta. La innovacion principal de EAGLE-4 respecto a generaciones anteriores es un unico borrador flexible que adapta dinamicamente su estrategia de decodificacion especulativa a distintos tamanos de lote, plataformas de hardware y cargas de trabajo.

Su relevancia es practica: en lugar de entrenar borradores especificos por escenario, EAGLE-4 pretende cubrir el espectro de despliegues (desde inferencia interactiva con lote 1 hasta serving de alto throughput) con un solo artefacto, reduciendo el coste de integracion en pipelines de aceleracion de inferencia. El modelo fue creado el 5 de diciembre de 2026 y actualizado el mismo dia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (familia EAGLE-4); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 961.888.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | eagle-4 (other); modelo objetivo sujeto a Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador mas alla de su encaje en la familia EAGLE-4, descrita como "Extrapolation Algorithm for Greater Language-model Efficiency". El modelo se emplea junto con la implementacion EAGLE-4 y el modelo objetivo Llama-3.1-8B-Instruct: el borrador propone tokens candidatos y el modelo objetivo los verifica, preservando la distribucion de salida del modelo grande. La innovacion declarada de esta generacion es un unico drafter flexible que ajusta dinamicamente la estrategia especulativa segun tamano de lote, hardware y carga de trabajo.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card cita como trabajos previos EAGLE (ICML 2024), EAGLE-2 (EMNLP 2024) y EAGLE-3 (NeurIPS 2025), que introdujeron respectivamente el replanteamiento de la incertidumbre de features, los arboles de borrador dinamicos y el training-time test; EAGLE-4 se presenta como preprint de 2026.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa sobre Llama-3.1-8B-Instruct.
- Propuesta de tokens candidatos verificados por el modelo objetivo, manteniendo la distribucion de salida.
- Adaptacion dinamica de la estrategia especulativa a distintos tamanos de lote.
- Adaptacion a distintas plataformas de hardware y cargas de trabajo con un unico borrador.
- No es un modelo de generacion de texto autonomo: no debe usarse sin el modelo objetivo y el codigo EAGLE-4.
- Soporte de tool calling, agentes, vision o audio: no disponible (no aplica como borrador).
- Capacidades multilingues: no disponible.

## Casos de uso

- Serving de Llama-3.1-8B-Instruct con latencia reducida: el borrador propone varios tokens por paso y el modelo objetivo los verifica en paralelo, disminuyendo el numero de pasos de decodificacion en produccion.
- Inferencia interactiva con lote 1: el diseno flexible de EAGLE-4 busca mantener ganancias incluso en escenarios de baja concurrencia, tipicos de asistentes en tiempo real.
- Despliegues de alto throughput con lotes grandes: la adaptacion dinamica al tamano de lote permite usar el mismo artefacto en entornos de serving con alta concurrencia.
- Portabilidad entre plataformas de hardware: al ser un unico drafter flexible, simplifica la integracion en infraestructuras heterogeneas sin reentrenar borradores por GPU.
- Evaluacion de tecnicas de decodificacion especulativa: util como referencia para investigadores que comparan EAGLE-4 con generaciones anteriores (EAGLE, EAGLE-2, EAGLE-3).
- Reduccion de coste en pipelines de generacion de codigo o texto largo sobre Llama-3.1-8B-Instruct, donde la decodificacion autoregresiva domina el tiempo total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 961.888.256 parametros, en precision de 16 bits el borrador ocupa aproximadamente 1,9 GB, cantidad que debe sumarse a la del modelo objetivo Llama-3.1-8B-Instruct.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si por tamano del borrador, pero no se confirma en la informacion disponible.
- Opciones de despliegue: requiere la implementacion EAGLE-4 (repositorio GitHub) junto con el modelo objetivo; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EAGLE-Corp/Llama-3.1-8B-Instruct-EAGLE4 | 961.888.256 | no disponible | Borrador especulativo para Llama-3.1-8B-Instruct | eagle-4 (other) | Hugging Face |
| EAGLE-3 (borradores previos) | no disponible | no disponible | Borrador especulativo, generacion anterior | no disponible | Referenciado en la model card |
| EAGLE-2 (borradores previos) | no disponible | no disponible | Borrador especulativo con arboles dinamicos | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativo entre EAGLE-4 y las generaciones anteriores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Llama-3.1-8B-Instruct y el codigo EAGLE-4 para funcionar.
- La licencia "eagle-4" es de tipo "other"; debe revisarse el LICENSE y el NOTICE del repositorio EAGLE-4 antes de cualquier uso comercial.
- El uso del modelo objetivo subyacente esta sujeto a la Llama 3.1 Community License de Meta, con sus propias restricciones.
- No se detallan sesgos conocidos ni tasas de alucinacion; al heredar la distribucion del modelo objetivo, estos riesgos dependen de Llama-3.1-8B-Instruct.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de adopcion muy limitado.
- No se especifican requisitos de version de la implementacion EAGLE-4 ni compatibilidad con frameworks de serving habituales.

## Enlaces

- Hugging Face: https://huggingface.co/EAGLE-Corp/Llama-3.1-8B-Instruct-EAGLE4
- Repositorio EAGLE-4 (codigo y setup): https://github.com/eagle-hq/EAGLE-4
- Paper EAGLE-4 (PDF): https://github.com/eagle-hq/EAGLE-4/blob/main/EAGLE4_Paper.pdf
- Licencia EAGLE-4: https://github.com/eagle-hq/EAGLE-4/blob/main/LICENSE
- NOTICE: https://github.com/eagle-hq/EAGLE-4/blob/main/NOTICE
- Web oficial EAGLE: https://eagle.ai/
- Modelos EAGLE en Hugging Face: https://huggingface.co/EAGLE-Corp
