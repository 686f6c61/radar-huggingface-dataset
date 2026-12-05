# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF es una compilacion en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO, un ajuste fino orientado a agentes de interfaz grafica movil (GUI agents) sobre el modelo base LiquidAI/LFM3-VL-2B de Liquid AI. El modelo recibe una captura de pantalla de un telefono Android junto con un objetivo en lenguaje natural y produce la siguiente accion a ejecutar sobre la interfaz, lo que lo convierte en un componente para automatizacion de tareas en dispositivos moviles.

El ajuste se realizo con GRPO (Group Relative Policy Optimization) sobre demostraciones grabadas y el autor lo clasifica explicitamente como modelo de desarrollo, conservado unicamente para reproducibilidad de resultados. La model card desaconseja su uso en produccion y remite a la version estable LFM3-VL-2B-MobileAgent. La compilacion GGUF esta pensada para ejecutarse con llama.cpp y reproduce exactamente los ficheros empleados en las evaluaciones publicadas del proyecto.

El modelo tiene 1.728.801.600 parametros reales (etiquetado comercialmente como 2B), ventana de contexto de 8192 tokens en la configuracion de servicio recomendada, soporte unicamente de ingles y licencia LFM Open License v1.0 heredada del modelo base. Su relevancia radica en ser un ejemplo abierto y reproducible de un agente visual movil de pequeno tamano ejecutable en hardware modesto mediante cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de vision con proyector), basado en LiquidAI/LFM3-VL-2B |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje); Q8_0 (proyector de vision mmproj) |
| Idiomas soportados | ingles |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | GGUF (fichero de lenguaje Q4_K_M + fichero mmproj de vision Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo multimodal LiquidAI/LFM3-VL-2B, que combina un modelo de lenguaje con una torre de vision y un proyector multimodal que traduce las representaciones visuales al espacio del modelo de lenguaje. El ajuste fino no modifico la torre de vision: el fichero `mmproj-LFM3-VL-2B-Q8_0.gguf` es identico al publicado por Liquid AI en LiquidAI/LFM3-VL-2B-GGUF. Solo se ajusto el modelo de lenguaje, que es el que se distribuye cuantizado en Q4_K_M.

El entrenamiento utilizo GRPO sobre demostraciones grabadas de interacciones con telefonos Android, con objetivos en ingles y una captura de pantalla por paso. El autor indica que el modelo nunca interactuo con un telefono real durante el entrenamiento: aprendio exclusivamente de demostraciones registradas. La compilacion GGUF se genero con llama.cpp (commit `cd959bae9`) mediante `convert_hf_to_gguf.py` a F16 y posterior `llama-quantize` a Q4_K_M, procedimiento que segun el autor reproduce byte a byte la compilacion de la version principal.

## Capacidades

- Comprension de capturas de pantalla de interfaces Android y produccion de la siguiente accion sobre la GUI (gui-agent, mobile-agent).
- Razonamiento de un solo paso visual: una imagen por paso, sin memoria mas alla del historial de texto de 8 pasos.
- Generacion de texto conversacional en ingles con formato de razonamiento tipo deepseek (`--reasoning-format deepseek` en llama.cpp), es decir, con etiquetas think.
- Entrada image-text-to-text: acepta imagen y texto y devuelve texto con la accion propuesta.
- No se documentan capacidades de tool calling, function calling generico, audio ni agentes multi-paso autonomos mas alla del bucle de 8 pasos de historial.

## Casos de uso

- Reproduccion de resultados de investigacion: el modelo existe para replicar las evaluaciones del proyecto lfm3-mobile-agent con los mismos ficheros GGUF y la misma configuracion de llama-server, por lo que su uso principal es la verificacion cientifica.
- Prototipado de agentes GUI moviles en local: permite experimentar con politicas de accion sobre capturas Android en un portatil sin GPU dedicada, dado el reducido tamano del modelo cuantizado (repo de 1,3 GB).
- Evaluacion comparativa de tecnicas de RL para agentes visuales: sirve como punto de referencia frente a la version estable LFM3-VL-2B-MobileAgent para medir el efecto de GRPO sobre demostraciones grabadas.
- Investigacion en vision-lenguaje de bajo coste: util para estudiar como un modelo de ~1,7B parametros interpreta elementos de interfaz (botones, campos de texto, listas) en capturas de pantalla.
- Docencia y experimentacion con llama.cpp: ejemplo practico de despliegue multimodal GGUF con proyector de vision separado (`--mmproj`) y contexto de 8192 tokens.
- Pruebas de integracion de pipelines de automatizacion en entornos controlados o emuladores, nunca en telefonos reales con cuentas, mensajes o pagos, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del repositorio GitHub del proyecto (docs/results.md) para las cifras de evaluacion, pero no incluye tablas numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 1,3 GB; el modelo de lenguaje Q4_K_M mas el proyector de vision Q8_0 caben holgadamente en menos de 3 GB de memoria, incluyendo la cache KV para 8192 tokens.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente toda la gama actual, e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, `-c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99`, tal como documenta el autor. No se mencionan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF (este) | 1.728.801.600 | 8192 | ingles | LFM Open License v1.0 | GGUF | Modelo de desarrollo, no recomendado para produccion |
| experimentalmachines/LFM3-VL-2B-MobileAgent | no disponible | no disponible | ingles (segun modelo base) | LFM Open License v1.0 (heredada) | no disponible | Version estable recomendada por el autor |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | safetensors y GGUF | Modelo base multimodal sin ajuste para agentes moviles |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducir resultados y recomienda no usarlo; la alternativa indicada es LFM3-VL-2B-MobileAgent.
- Riesgo operativo: no debe dejarse actuar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo ingles: los objetivos deben formularse en ingles; no hay soporte multilingue documentado.
- Memoria limitada: una captura por paso y sin memoria mas alla del historial de texto de 8 pasos, lo que restringe tareas largas o con cambios de contexto.
- Entrenado solo con demostraciones grabadas, nunca con interaccion en un telefono real: puede generalizar mal ante estados de pantalla no vistos.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la accion propuesta, no cuantificado en la informacion disponible.
- Sesgos: no se documentan sesgos especificos; al ser un ajuste sobre datos de demostracion en ingles y Android, hereda los sesgos del modelo base y del conjunto de demostraciones.
- Licencia LFM Open License v1.0: es necesario revisar el fichero LICENSE para conocer las restricciones de uso comercial antes de cualquier despliegue.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO
- Version estable recomendada: https://huggingface.co/experimentalMachines/LFM3-VL-2B-MobileAgent
- Modelo base de Liquid AI (GGUF): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Modelo base de Liquid AI (original): https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados de evaluacion: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guia de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
