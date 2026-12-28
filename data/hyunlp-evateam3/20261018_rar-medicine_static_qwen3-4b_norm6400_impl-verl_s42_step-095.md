# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-095

## Resumen
Checkpoint de ajuste fino (step 95, semilla 42) del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por la organizacion hyunlp-evateam3 como parte de un piloto denominado "rar-medicine_static". Se trata de un experimento de entrenamiento sobre datos de dominio medico ("medicine"), generado con el framework veRL y FSDP, y distribuido en formato Transformers BF16 junto al checkpoint nativo original.

El modelo deriva de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros con soporte de generacion de texto conversacional y modulo de razonamiento en etiquetas think. El repositorio tiene 25,7 GB, lo que sugiere la inclusion de multiples artefactos (export BF16 y checkpoint nativo de veRL/FSDP en `original_checkpoint/`).

Su relevancia es limitada y experimental: no presenta descargas ni likes, no documenta el dataset, la composicion del entrenamiento ni resultados de evaluacion, y la model card apenas contiene metadatos del run. Debe considerarse un artefacto de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el export del repositorio esta en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors / Transformers BF16; checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con alrededor de 4.000 millones de parametros y modo conversacional instruct. La arquitectura base incluye un modo de razonamiento controlado mediante etiquetas think, aunque en este checkpoint no se documenta si dicho modo se preserva o se ha alterado tras el ajuste.

El entrenamiento se ha realizado con el framework veRL (implementacion escalable de RL para modelos de lenguaje) sobre FSDP, en el run `261018_medicine_static_pilot_seed42`, alcanzando el paso 95 con semilla 42. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o refuerzo puro. Tampoco se detallan innovaciones tecnicas adicionales. El repositorio conserva el checkpoint nativo exacto en `original_checkpoint/` junto a los metadatos, lo que facilita la reproducibilidad del run.

## Capacidades
- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen3-4B-Instruct-2507.
- Modo de razonamiento mediante etiquetas think (segun las capacidades del modelo base; no verificado en este checkpoint).
- Ajuste especifico en dominio medico segun el nombre del run ("rar-medicine_static"), aunque no se documenta que tarea concreta cubre.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint (el modelo base lo soporta).
- Soporte de agentes y razonamiento multi-paso: no verificado en este checkpoint.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso
- Evaluacion de investigacion en dominio medico: el checkpoint permite reproducir el run `261018_medicine_static_pilot_seed42` paso 95 y comparar su comportamiento con el modelo base Qwen3-4B-Instruct-2507 en tareas clinicas o biomedicas.
- Experimentos de ajuste fino reproducible: al incluir el checkpoint nativo veRL/FSDP en `original_checkpoint/`, sirve como punto de partida o referencia para validar pipelines de RL con veRL.
- Generacion de texto en entornos de laboratorio: puede desplegarse con Transformers o text-generation-inference para pruebas controladas de generacion conversacional en castellano o ingles (idiomas no confirmados).
- Prototipado de asistentes medicos internos: util para explorar respuestas sobre terminologia o conceptos medicos, siempre con revision humana y sin uso clinico directo.
- Comparacion de checkpoints intermedios: al disponer de un paso concreto (step 95) y semilla fija, permite estudiar la evolucion del entrenamiento frente a otros pasos del mismo run.
- Integracion en pipelines de evaluacion automatica: el export BF16 en safetensors es compatible con transformers y text-generation-inference, lo que facilita incluirlo en baterias de benchmarks internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones basadas en 4B parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para inferencia en BF16 sin problemas de memoria.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas usando cuantizacion de 4-8 bits.
- Opciones de despliegue: Transformers (formato nativo del repo), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no incluidas en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b... | 4B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint experimental de veRL, dominio medico |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base instruct de referencia |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Version base sin ajuste instruct |
| Llama 3.2 3B Instruct | 3B | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face / Meta | Alternativa densa de tamano similar con licencia restrictiva |

## Limitaciones y advertencias
- Modelo experimental sin documentacion de dataset ni de evaluacion: no hay evidencia publicada de mejora sobre el modelo base.
- Riesgo de alucinacion elevado en dominio medico; no debe usarse para diagnostico, tratamiento ni decisiones clinicas sin supervision experta.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- No se documenta la longitud de contexto efectiva tras el ajuste; asumir la del modelo base sin confirmacion.
- El repositorio ocupa 25,7 GB, en parte por duplicar el export BF16 y el checkpoint nativo; prever espacio en disco y ancho de banda de descarga.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad sobre el uso en ambito sanitario recae en el desplegador.
- Sin descargas ni likes: no existe validacion comunitaria del checkpoint.

## Enlaces
- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-095
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Organizacion autora: https://huggingface.co/hyunlp-evateam3
