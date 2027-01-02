# Beer-Gut-Boomer/Hunky-Dory-Dory2.0-4B-Pascal-sm61-GGUF

## Resumen

Hunky Dory Dory 2.0 4B Pascal sm61 GGUF es una distribucion cuantizada en GGUF del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario Beer-Gut-Boomer. El paquete, en fase de vista previa publica (v0.1.0-preview), combina una cuantizacion Q4_K-Pure del modelo de 4B parametros con cabezas borrador EAGLE-3 de decodificacion especulativa entrenadas con unos 16,7 millones de tokens reales. El objetivo es ofrecer pesos "universales" que funcionen en GPUs antiguas NVIDIA Pascal (sm_61) y Turing (sm_75) sin recuantizar, acompanados de un motor de inferencia propio en CUDA.

El modelo resuelve un problema concreto: la mayoria de los runtimes modernos (llama.cpp estandar, Ollama, vLLM con kernels genericos) no implementan la atencion lineal hibrida GDP con bucle k=4 (124 capas virtuales) ni las cabezas EAGLE-3 en Pascal, por lo que el rendimiento y la precision FP64 de la reduccion del bucle se degradan. Hunky Dory proporciona tanto los pesos como un motor clean-sheet en C++17/CUDA 12.9 que si implementa esos kernels.

Es relevante ahora porque demuestra que un modelo de 4B con arquitectura hibrida puede ejecutarse en GPUs consumer de 4-6 GB de VRAM (por ejemplo GTX 1050 Ti o Dual P6000) gracias a la cuantizacion Q4_K y a la decodificacion especulativa, ampliando el acceso a inferencia local de modelos conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal GDP en bucle k=4 (124 capas virtuales) y cabezas borrador EAGLE-3; no se detalla la arquitectura exacta del modelo base en la informacion disponible |
| Parametros totales | 4.116.202.816 (~4,1B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K-Pure (F32 en normas y routers, Q4_K/Q6_K/Q8_0, sin Q3_K, Q5_K, IQ* ni F16/BF16); cabezas EAGLE-3 en Q4_K y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (el campo license aparece como "other" con license_name openmdw-1.1); el repositorio del motor es AGPL-3.0-or-later |
| Formato de pesos | GGUF (universal-gguf); tamano del repo 3,3 GB |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs Dory 2.0 4B en BF16, con una arquitectura hibrida de atencion lineal GDP (Gated Delta Product o similar, segun la nomenclatura del autor) con bucle k=4 que genera 124 capas virtuales, combinada con un mecanismo de decodificacion especulativa EAGLE-3. El autor describe "acumuladores FP64 para la reduccion del bucle" y kernels especificos para Pascal con instrucciones IDP.4A, lo que sugiere que la reduccion de las multiples iteraciones del bucle se hace en doble precision para mantener la estabilidad numerica del modelo BF16.

La cuantizacion se ha realizado con un metodo denominado imatrix y "Q4_K-Pure": cuantizacion lineal de ancho de bits par en todas las capas lineales, manteniendo las normas y routers en F32, sin tablas de busqueda especificas de hardware (IQ*) ni cuantizaciones de ancho impar. Las cabezas borrador EAGLE-3 se entrenaron en una primera etapa (Stage-1) con 16.715.776 tokens reales de 20M previstos. El autor menciona futuras etapas: Stage-2 con un borrador de 100M+ tokens y Stage-3 con ajuste on-policy sobre 6.000 trazas con etiquetas think. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base, si hubo RLHF/DPO ni la composicion de tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Decodificacion especulativa mediante cabezas EAGLE-3 de 16,7M de tokens, pensada para acelerar la generacion en GPUs Pascal y Turing con kernels especificos.
- Ejecucion universal en multiples backends: los pesos GGUF no requieren recuantizacion entre arquitecturas NVIDIA (Pascal, Turing, Ampere, Ada, Hopper, Blackwell), Intel Arc (Xe2) y AMD, segun la documentacion del autor.
- Soporte de razonamiento con etiquetas think (mencionado en el plan de Stage-3, no confirmado en la version actual).
- Integracion mediante API compatible con OpenAI /v1/chat/completions a traves del servidor swarm del motor Hunky Dory (repo AGPL-3.0-or-later).
- Capacidades de tool calling o agentes: no disponible en la informacion proporcionada.
- Multilingue: solo ingles (tag language en).

## Casos de uso

- Inferencia local en GPU Pascal: desplegar un modelo conversacional de 4B en una GTX 1050 Ti o Dual P6000 gracias a la cuantizacion Q4_K (unos 3,1 GB) y a los kernels IDP.4A del motor Hunky Dory, que evitan derivar a memoria no local (STL/LDL=0) y mantienen precision FP64 en la reduccion del bucle.
- Aceleracion de generacion en entornos con VRAM limitada: las cabezas EAGLE-3 de decodificacion especulativa permiten proponer varios tokens por paso y validarlos, reduciendo latencia en tarjetas antiguas donde el compute es el cuello de botella.
- Despliegue universal multisistema: servir los mismos pesos en un parque heterogeneo de GPUs NVIDIA, Intel Arc y AMD sin recuantizar; el dispatcher Hardware Sense selecciona el modulo nativo correspondiente (sm_61, sm_75, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120).
- Servidor conversacional compatible con OpenAI: integrar el modelo detras de cualquier cliente que consuma /v1/chat/completions, util para prototipar asistentes o demos sin adaptar el frontend.
- Investigacion de cuantizacion y kernels: usar el modelo como banco de pruebas para validar que la cuantizacion lineal de ancho par (Q4_K/Q6_K/Q8_0 + F32) se comporta igual en Pascal y en Ampere, segun la guia de cuantizacion del autor.
- Evaluacion de decodificacion especulativa: comparar el rendimiento de las cabezas EAGLE-3 Stage-1 (16,7M tokens) frente a generar sin borrador en el motor Hunky Dory, para medir el impacto en throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo menciona barridos de precisión con N=200 y pruebas de hardware multi-tarjeta como trabajo futuro, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1-3,5 GB para los pesos Q4_K-Pure (el paquete de vista previa ocupa ~3,1 GiB) mas la cache KV y el contexto, que no se detalla.
- GPU recomendadas: NVIDIA Pascal (1050 Ti a Dual P6000, sm_61, requiere el motor Pascal Factory Hunky Dory para rendimiento maximo), Turing (RTX 2060 a 2080 Ti, T4, sm_75), Ampere/Ada (A100, RTX 3060/3090, L4, RTX 4070/4090, sm_80/86/89), Hopper/Blackwell (H100, B200, RTX 5090, sm_90/100/120).
- Cabe en GTX 1050 Ti (4 GB) y en GPUs consumer de 4-6 GB; tambien en tarjetas de 8 GB o mas sin problemas.
- Opciones de despliegue: motor propietario Hunky Dory (C++17/CUDA 12.9, AGPL-3.0-or-later), con servidor OpenAI compatible y GUI SDL2+OpenGL3; llama.cpp y Ollama no incluyen los kernels de Dory 2.0, aunque los pesos GGUF son universales y podrian usarse en cualquier motor capaz de Dory 2.0 (Vulkan/Xe2/ROCm planificados para Intel Arc y AMD).
- Latencia y throughput: no disponible; el autor indica que las pruebas de velocidad multi-tarjeta estan pendientes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento para establecer una comparativa cuantitativa. Como referencia estructural, el paquete compite en el mismo espacio que cualquier distribucion GGUF Q4_K de un modelo de 4B parametros, pero no se ofrecen cifras de MMLU, HumanEval u otros benchmarks.

## Limitaciones y advertencias

- Modelo en fase de vista previa (v0.1.0-preview): el propio autor lo califica de preliminar; no hay garantias de estabilidad de pesos, motores o interfaz.
- Solo ingles: no se ha validado ni soportado espanol u otros idiomas.
- Licencia openmdw-1.1: es una licencia distinta de Apache 2.0 o MIT; el campo license del Hub aparece como "other" con license_name openmdw-1.1. Debe revisarse antes de uso comercial o redistribucion.
- El motor de inferencia Hunky Dory esta bajo AGPL-3.0-or-later: el uso como servicio en red puede obligar a publicar modificaciones bajo esa licencia.
- Requisito de motor especifico para rendimiento en Pascal: llama.cpp y Ollama estandar carecen de los kernels Dory 2.0 (atencion GDP en bucle k=4, EAGLE-3, FP64) y no alcanzaran el rendimiento ni la precision descritos.
- Riesgo de alucinacion y sesgos: no disponible; no se publican evaluaciones de sesgo ni de fidelidad.
- Contexto: no se especifica la longitud de contexto soportada, por lo que no puede garantizarse el comportamiento en conversaciones largas.
- Las cabezas EAGLE-3 son de Stage-1 (16,7M tokens de 20M previstos): pueden existir tasas de aceptacion menores que las de una version final; el autor anuncia Stage-2 y Stage-3.
- Datos de hardware y precision (N=200) pendientes: el autor reconoce que los barridos no estan publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Hunky-Dory-Dory2.0-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio del motor y GUI: https://github.com/Hypo30285/Hunky-Dory
- Etiqueta de release de vista previa: https://github.com/Hypo30285/Hunky-Dory/tree/v0.1.0-preview
- Kernel CUDA sm_61: https://github.com/Hypo30285/Hunky-Dory/blob/main/modules/arch_dory2/arch_dory2_sm61.cu
- Modulo nativo sm_75: https://github.com/Hypo30285/Hunky-Dory/blob/main/modules/arch_dory2/arch_dory2_sm75.cu
- Guia de cuantizacion: https://github.com/Hypo30285/Pascal-Model-Quantization-Guide
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
