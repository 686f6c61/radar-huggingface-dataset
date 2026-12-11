# amd/EXAONE-3.5-2.4B-Instruct_rai_1.9.0_m_1.0.3_npu

## Resumen

EXAONE-3.5-2.4B-Instruct es un modelo de lenguaje de 2.400 millones de parametros desarrollado originalmente por LG AI Research, publicado bajo licencia EXAONE AI Model License. Esta ficha concreta corresponde a una conversion realizada por AMD para su plataforma Ryzen AI, distribuida en formato ONNX y optimizada para ejecutarse sobre la NPU integrada en los procesadores Ryzen AI (arquitectura XDNA). El sufijo `rai_1.9.0_m_1.0.3_npu` indica la version del runtime Ryzen AI (1.9.0), la version del modelo compilado (1.0.3) y el destino de ejecucion (NPU).

El modelo base EXAONE-3.5-2.4B-Instruct es un transformer decoder-only denso, afinado con instrucciones y disenado para tareas de generacion de texto, razonamiento y conversacion en ingles y coreano. Su tamano compacto lo hace apto para despliegue en hardware de consumo, y esta variante de AMD traslada esa capacidad al ecosistema de PC con NPU, permitiendo inferencia local con bajo consumo energetico sin depender de GPU dedicada.

La relevancia de esta publicacion es fundamentalmente de infraestructura: no introduce mejoras en el modelo base, sino que demuestra el pipeline de cuantizacion y compilacion de AMD para llevar un LLM de 2.4B a la NPU de Ryzen AI. El repositorio esta restringido (gated) y no presenta descargas ni likes en el momento de la consulta, lo que sugiere una publicacion reciente o de circulacion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base EXAONE-3.5-2.4B-Instruct) |
| Parametros totales | 2.400 millones (2.4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (formato ONNX compilado para NPU Ryzen AI; el pipeline `rai` implica cuantizacion especifica para XDNA, sin detalle publicado) |
| Idiomas soportados | ingles (segun tags); el modelo base soporta ingles y coreano |
| Licencia | other (EXAONE AI Model License, heredada del modelo base) |
| Formato de pesos | ONNX (compilado para NPU Ryzen AI, runtime 1.9.0, modelo 1.0.3) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base EXAONE-3.5-2.4B-Instruct de LG AI Research: un transformer decoder-only denso con atencion multi-cabeza estandar, pre-normalizacion RMSNorm y activacion SwiGLU, siguiendo el diseno habitual de la familia EXAONE 3.5. El modelo base fue entrenado sobre un corpus multilingue (predominantemente ingles y coreano) y posteriormente afinado con instrucciones mediante tecnicas de alineacion (SFT y preferencia), aunque los detalles exactos de composicion del dataset, numero de tokens y metodos de RLHF no se detallan en la informacion disponible para esta ficha.

La innovacion de esta publicacion no esta en el entrenamiento sino en el pipeline de despliegue de AMD: el modelo se convierte a ONNX, se cuantiza y se compila para la NPU XDNA de Ryzen AI mediante el runtime `rai` version 1.9.0. Este proceso implica una grafica estatica optimizada para el acelerador, con soporte de operadores limitado al conjunto que la NPU implementa en hardware. No se documenta en la informacion proporcionada si se aplicaron tecnicas como decodificacion especulativa, atencion lineal o poda.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico y respuesta a instrucciones (modelo instruct).
- Generacion de codigo y resolucion de problemas matematicos simples, heredado del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado para esta variante.
- Capacidades multilingues: limitadas a ingles segun los tags del repositorio (el modelo base anade coreano).
- Capacidad especial: ejecucion en NPU Ryzen AI con bajo consumo, orientada a inferencia local en PC.
- Vision y audio: no soportados (modelo solo texto).

## Casos de uso

- Asistente local en PC con Ryzen AI: el modelo se ejecuta sobre la NPU integrada, liberando CPU y GPU para otras tareas y reduciendo el consumo energetico en comparacion con inferencia en CPU.
- Generacion de texto offline y privada: al ejecutarse localmente, los datos no salen del dispositivo, adecuado para entornos con requisitos de confidencialidad.
- Prototipado de aplicaciones de chat en portatiles Ryzen AI: permite validar flujos conversacionales sin infraestructura cloud.
- Autocompletado y redaccion asistida en herramientas de escritorio: el tamano de 2.4B y la latencia de NPU permiten respuestas interactivas en aplicaciones ofimaticas.
- Educacion y demos de IA en el borde: util para mostrar inferencia de LLM en hardware de consumo dentro de talleres o cursos.
- Filtrado y clasificacion de texto en local: tareas de extraccion o resumen de documentos cortos con requisitos de baja latencia y sin conexion.
- Integracion en pipelines ONNX Runtime: al estar en formato ONNX, puede embeberse en aplicaciones .NET o C++ que ya usan el stack de AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en la NPU Ryzen AI, no en GPU. El repo ocupa 2.0 GB, lo que da una idea del peso del artefacto ONNX cuantizado.
- GPU recomendadas: no aplica para esta variante (destinada a NPU XDNA de Ryzen AI).
- Compatibilidad con GPU de consumo: no es el objetivo de esta publicacion; para GPU se usaria el modelo base en formato safetensors o GGUF.
- NPU requerida: procesador AMD Ryzen AI compatible con el runtime `rai` 1.9.0 (serie Ryzen 7040/8040/Strix Point o posterior, segun soporte del runtime; verificar en la documentacion oficial de AMD).
- Opciones de despliegue: Ryzen AI Software stack / ONNX Runtime con execution provider de Ryzen AI. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en esta variante ONNX-NPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct (AMD, NPU) | 2.4B | no disponible | ONNX para NPU Ryzen AI | other (EXAONE) | gated en HF |
| EXAONE-3.5-2.4B-Instruct (original, LG AI) | 2.4B | no disponible | safetensors | EXAONE AI Model License | publico en HF |
| Qwen2.5-3B-Instruct | 3.1B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | publico en HF |
| Llama-3.2-3B-Instruct | 3.2B | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | gated en HF |

La comparativa con Qwen2.5-3B y Llama-3.2-3B es orientativa por tamano y categoria (LLM pequenos para inferencia local); los datos de contexto y licencia de esos modelos son los publicos habituales, mientras que para la variante AMD no se dispone de contexto ni benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "other": se hereda la EXAONE AI Model License del modelo base, que impone restricciones de uso comercial y requiere revision legal antes de produccion.
- Idiomas: los tags solo declaran ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Formato especifico: el artefacto ONNX esta compilado para NPU Ryzen AI y no es portable a otros aceleradores ni a GPU convencional.
- Riesgo de alucinacion: inherente a modelos de 2.4B; la ventana de contexto reducida (no documentada) limita el razonamiento sobre documentos largos.
- Sesgos: no documentados en la informacion disponible; el modelo base puede reflejar sesgos de su corpus de entrenamiento (predominantemente ingles y coreano).
- Sin benchmarks publicados para esta variante: no hay evidencia de que la cuantizacion para NPU preserve la calidad del modelo base.
- Soporte de tool calling y agentes no confirmado para esta variante.
- Dependencia del runtime `rai` 1.9.0: cambios de version del stack de AMD pueden romper la compatibilidad del artefacto.

## Enlaces

- Hugging Face (variante AMD para NPU): https://huggingface.co/amd/EXAONE-3.5-2.4B-Instruct_rai_1.9.0_m_1.0.3_npu
- Modelo base EXAONE-3.5-2.4B-Instruct (LG AI Research): https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Ryzen AI Software (AMD): https://www.amd.com/en/developer/resources/ryzen-ai-software.html
- Documentacion de ONNX Runtime: https://onnxruntime.ai/
