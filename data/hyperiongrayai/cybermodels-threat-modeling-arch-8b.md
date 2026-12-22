# HyperionGrayAI/cybermodels-threat-modeling-arch-8b

## Resumen

HyperionGrayAI/cybermodels-threat-modeling-arch-8b es un adaptador LoRA de rango 8 publicado por Hyperion Gray sobre el modelo base Qwen/Qwen3-8B, especializado en modelado de amenazas y arquitectura de sistemas seguros. Forma parte de la familia Cybermodels v0.4, una coleccion de especialistas en seguridad defensiva entrenados con una tecnica que el autor denomina GPUless native averaged MeZO + pTPU VNNI, un metodo de ajuste eficiente en parametros que no requiere GPU dedicada durante el entrenamiento.

El adaptador se distribuye en formato PEFT (adapter_model.safetensors y adapter_config.json) junto con un indice de referencia SQLite FTS5 empaquetado para recuperacion offline y un GGUF v3 LoRA nativo para llama.cpp. El alcance declarado es estrictamente defensivo: modelado sistematico STRIDE/LINDDUN, verificacion de fronteras de confianza, diseno fail-closed, contencion de radio de impacto y revisiones de arquitectura alineadas con NIST CSF 2.0 y NIST 800-53.

La relevancia actual radica en su enfoque de bajo coste computacional (adaptacion de rango 8 sobre lm_head con MeZO) y en la evaluacion con fuga cero de pasajes entre particiones de entrenamiento y prueba, un criterio de rigor poco habitual en adaptadores de dominio. El modelo solo declara soporte para ingles y la licencia Apache 2.0 heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA de rango 8 sobre lm_head (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | GGUF v3 LoRA nativo para llama.cpp; el resto depende del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors), GGUF v3 LoRA (adapter.gguf), adapter_config.json, references.sqlite |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con adaptacion dispersa sobre la capa lm_head, montado sobre Qwen/Qwen3-8B. El entrenamiento se realizo con la tecnica propietaria del autor denominada GPUless native averaged MeZO + pTPU VNNI: MeZO es un optimizador zeroth-order (zero-order stochastic optimization) que estima gradientes sin retropropagacion completa, y la variante "averaged" promedia iteraciones para estabilizar el ajuste. pTPU VNNI hace referencia a inferencia/entrenamiento sobre unidades de procesamiento con instrucciones VNNI (Vector Neural Network Instructions) en CPU, lo que explica la etiqueta gpuless.

El autor declara explicitamente "zero passage leakage between train and held-out splits", es decir, que ningun pasaje de texto de entrenamiento aparece en el conjunto de evaluacion retenido. El adaptador se acompana de un indice FTS5 SQLite empaquetado (references.sqlite) para recuperacion offline, lo que sugiere un flujo de trabajo RAG donde el modelo combina conocimiento parametrico con pasajes recuperados localmente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en el dominio de seguridad defensiva y arquitectura de sistemas.
- Modelado de amenazas sistematico con metodologias STRIDE y LINDDUN.
- Verificacion de fronteras de confianza (trust boundaries) y diseno fail-closed.
- Analisis de contencion de radio de impacto (blast-radius containment).
- Revisiones de arquitectura alineadas con NIST CSF 2.0 y NIST 800-53.
- Integracion con recuperacion aumentada (RAG) mediante el indice FTS5 SQLite incluido, con evaluacion especifica en condicion test-rag.
- Capacidad de ajuste sobre el modelo base Qwen3-8B, por lo que hereda sus capacidades generales de generacion, razonamiento y codigo (no verificadas en la informacion disponible para este adaptador).
- Soporte de etiquetas think heredado del modelo base Qwen3 (no confirmado en la informacion disponible).
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Revision de arquitectura de sistemas: el modelo puede recibir un diagrama o descripcion textual de una arquitectura y producir un analisis STRIDE por componente, identificando fronteras de confianza y activos criticos. Es adecuado porque el adaptador fue entrenado especificamente en metodologias STRIDE/LINDDUN y revisiones NIST.
- Modelado de amenazas asistido por RAG: combinando el adaptador con el indice FTS5 incluido (references.sqlite), un equipo de seguridad puede recuperar pasajes de referencia y pedir al modelo que los aplique a un sistema concreto. La evaluacion test-rag del autor (89,69% Top-1) respalda este flujo.
- Auditoria de cumplimiento NIST: el modelo puede mapear controles de un sistema frente a NIST CSF 2.0 y NIST 800-53, generando borradores de justificacion y brechas. Es util porque el entrenamiento cubre explicitamente ambos marcos.
- Diseno fail-closed en pipelines de datos: para arquitecturas de procesamiento de datos sensibles, el modelo puede proponer mecanismos de fallo seguro y puntos de verificacion de fronteras de confianza, reduciendo el riesgo de exposicion por defecto.
- Formacion y documentacion interna: generar guias de modelado de amenazas y checklists de revision para equipos de desarrollo, aprovechando el conocimiento estructurado del dominio.
- Analisis de radio de impacto: dado un incidente o un cambio arquitectonico, el modelo puede razonar sobre la contencion del impacto y proponer segmentacion o aislamiento. Es adecuado por su entrenamiento en blast-radius containment.
- Integracion en flujos offline o air-gapped: al distribuirse como LoRA PEFT y GGUF v3 con indice SQLite local, puede desplegarse en entornos sin conectividad, algo relevante en seguridad defensiva.

## Benchmarks y rendimiento

El autor publica una evaluacion retenida con fuga cero de pasajes entre particiones:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (test-closed) | 2267 | 41,11% | 41,24% | 3,466 | 3,455 |
| Con recuperacion FTS5 (test-rag) | 3045 | 88,83% | 89,69% | 0,856 | 0,820 |

Observaciones: la mejora del adaptador sobre el base es marginal en modo cerrado (+0,13 puntos de Top-1) y algo mayor con RAG (+0,86 puntos). La diferencia principal entre condiciones proviene de la recuperacion FTS5, no del ajuste LoRA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA es de rango 8 y su huella adicional es pequena, pero el requisito dominante es el del modelo base Qwen3-8B (tipicamente entre 16 y 18 GB en FP16/BF16 y del orden de 5 a 6 GB en cuantizacion Q4, cifras orientativas no confirmadas en la informacion disponible).
- GPU recomendadas: no especificadas por el autor. Para el base Qwen3-8B son razonables A100, H100, L40S o RTX 4090; el adaptador no anade requisitos propios significativos.
- Cabe en GPU de consumo: si, siempre que el base Qwen3-8B quepa en cuantizacion (por ejemplo Q4) en GPUs de 8 a 12 GB; no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp (el autor incluye adapter.gguf v3 LoRA nativo), PEFT con transformers, vLLM o TGI para el base con adaptador; el indice FTS5 SQLite se usa como capa de recuperacion local.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el entrenamiento se realizo sin GPU (GPUless, pTPU VNNI), pero la inferencia no esta restringida a CPU segun la informacion disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia estructural, el adaptador se compara internamente contra su propio modelo base Qwen/Qwen3-8B en la tabla de evaluacion del autor (ver seccion de benchmarks). No se dispone de datos de otros adaptadores de seguridad defensiva comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al heredar el base Qwen3-8B, puede arrastrar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; la evaluacion test-closed (41,24% Top-1) muestra que sin recuperacion el rendimiento es bajo, por lo que se recomienda usar el flujo RAG con references.sqlite.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se especifica y depende del base Qwen3-8B.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3-8B (que debe verificarse por separado).
- Alcance estricto: el autor limita el modelo a seguridad defensiva y conocimiento de ingenieria de sistemas; no debe usarse para fines ofensivos.
- Mejora marginal del adaptador: en modo cerrado la diferencia frente al base es minima (+0,13 puntos Top-1), por lo que el valor real del adaptador depende del flujo de recuperacion FTS5.
- Caveat de produccion: el adaptador LoRA requiere cargar el base Qwen3-8B; el indice references.sqlite es un artefacto empaquetado que debe mantenerse sincronizado con el adaptador.
- El recuento de parametros del repositorio no esta verificado y el tamano del repo es 0.0 GB, lo que sugiere que los pesos del adaptador o los archivos auxiliares pueden no estar completamente reflejados en el recuento.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-threat-modeling-arch-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
