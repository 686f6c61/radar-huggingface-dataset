# artao/c43-d8be-a

## Resumen

koth-v4r-w-1205 v1 king es un modelo de lenguaje publicado por el usuario artao en Hugging Face bajo el identificador artao/c43-d8be-a. Se distribuye en formato GGUF y se presenta como el "rey" (baseline por defecto) de la competicion King of the TPN (koth-v4r-w-1205, version 1), generada por True Performance Network. No es un modelo entrenado desde cero con una model card convencional, sino un artefacto derivado y evaluado dentro de un marco de competicion de compresion/cuantizacion, segun indican las etiquetas tao-performance-network y el propio README.

El repositorio contiene un unico fichero de pesos (model.gguf) y ocupa aproximadamente 0,1 GB. El dato de parametros reales en safetensors es de 134.515.008 parametros (unos 134,5 millones), lo que situa al modelo en la categoria de modelos pequenos, aptos para inferencia en CPU o GPUs de consumo. La model card indica un consumo medido de memoria GPU de 550.912 KB (unos 538 MB) y un resultado de KL de 0,309 nats en P99 frente a un control F16 sobre el corpus privado de la competicion.

Su relevancia es acotada: no hay informacion publica sobre arquitectura base, datos de entrenamiento, idiomas ni licencia, y el pipeline no esta declarado. Debe tratarse como un artefacto de competicion experimental y no como un modelo listo para produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado en GGUF; arquitectura base no declarada) |
| Parametros totales | 134.515.008 (aprox. 134,5 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero GGUF; el nivel de cuantizacion no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (model.gguf); el dato de parametros proviene de safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base: la model card no declara si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un SSM. El unico dato estructural verificable es el recuento de parametros (134.515.008) y el formato de distribucion (GGUF). El tag tao-performance-network sugiere que el artefacto procede de un pipeline de optimizacion o compresion evaluado dentro de la competicion King of the TPN, pero no se detalla el proceso.

Respecto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset, uso de RLHF o DPO ni innovaciones tecnicas. La model card unicamente aporta metricas de fidelidad: un KL de 0,309 nats en P99 (control F16 frente al candidato sobre el corpus privado de la competicion) y un score KL de 0,7342. El autor advierte que la media de KL de la seccion Fidelity es una medicion distinta, por lo que no deben compararse directamente. El modelo se marca como "prepared for testnet; not a competition result", es decir, una linea base de arranque y no un resultado final de competicion.

## Capacidades

- Generacion de texto conversacional: la etiqueta conversational indica uso previsto para dialogo, aunque no se detalla la calidad ni el formato de prompt.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingues ni idiomas cubiertos.
- No se declaran capacidades especiales (modo thinking, vision, audio, decodificacion especulativa).
- El unico rendimiento documentado es la fidelidad de compresion frente al control F16 (KL), no capacidades funcionales.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia para medir la perdida de fidelidad (KL) de un pipeline de compresion frente a un control F16, replicando la metodologia de la competicion.
- Pruebas de integracion con runtimes GGUF: al ser un fichero unico de 0,1 GB, es util para validar cargas en llama.cpp u otros motores compatibles con GGUF antes de desplegar modelos mayores.
- Prototipado de chat en entornos con recursos muy limitados: con ~538 MB de memoria GPU medida, puede ejecutarse en hardware modesto para pruebas de interfaz conversacional.
- Benchmarking interno de infraestructura: sirve para medir latencia y throughput de un endpoint compatible con la API de Hugging Face (tag endpoints_compatible) sin consumir GPUs de gama alta.
- Docencia y experimentacion: su tamano reducido permite estudiar el efecto de la cuantizacion en la perplexity y en la divergencia KL en un entorno controlado.
- Participacion en la competicion King of the TPN: el artefacto esta pensado como baseline de testnet para comparar candidatos posteriores dentro del mismo marco.

## Benchmarks y rendimiento

| Benchmark | Score |
|---|---|
| fluid_knowledge | 0,0850 |
| kl | 0,7342 |

Datos adicionales de la model card: KL de 0,309 nats en P99 (control F16 frente al candidato sobre el corpus privado de la competicion). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por lo que no es posible comparar con modelos de proposito general.

## Requisitos de hardware

- VRAM estimada: unos 538 MB de memoria GPU segun la medicion del autor (550.912 KB); en CPU la huella es del orden de 0,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo moderna (GTX 1050 en adelante, RTX 3050/4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo API de Hugging Face. No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (artefactos de competicion de cuantizacion con arquitectura no declarada) y la informacion proporcionada no incluye alternativas con las que contrastar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin autorizacion explicita del autor.
- Arquitectura, contexto e idiomas no declarados: imposible evaluar su idoneidad para tareas concretas sin pruebas propias.
- Es un baseline de testnet, no un resultado de competicion ni un modelo validado en produccion.
- Las metricas publicadas (KL, fluid_knowledge) miden fidelidad de compresion, no calidad generativa; no deben interpretarse como rendimiento en tareas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- El nivel de cuantizacion del GGUF no se especifica, lo que dificulta reproducir las mediciones.
- Sin datos de entrenamiento ni de composicion del corpus, no es posible auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/artao/c43-d8be-a
- Repositorio asociado a True Performance Network: no disponible
- Paper o blog de la competicion King of the TPN: no disponible
- Demo o espacio de inferencia: no disponible
