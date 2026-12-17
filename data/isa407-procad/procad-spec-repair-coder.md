# isa407-procad/ProCAD-spec-repair-coder

## Resumen

ProCAD-spec-repair-coder es un ajuste fino de segunda etapa (stage-2 QLoRA) del modelo BBexist/ProCAD-coder, orientado a la generación y reparación automática de código CAD en CadQuery a partir de especificaciones textuales. Lo desarrolla el usuario isa407-procad y se publica bajo licencia Apache 2.0 en Hugging Face. Su propósito es corregir trayectorias de diagnóstico y reparación de modelos CAD: dado un script CadQuery que falla en el análisis sintáctico (L1 AST) o en la validación geométrica con OpenCASCADE (L2 OCCT B-rep), el modelo genera una versión corregida.

El modelo se entrena sobre 7.418 trayectorias de reparación condicionadas por especificación, con un conjunto de validación de 343 muestras y un protocolo declarado de cero solapamiento con el conjunto de test. La arquitectura subyacente es Qwen2 (Qwen2.5 en los tags), adaptada con QLoRA sobre el checkpoint base ProCAD-coder. El repositorio ocupa 15,2 GB en formato safetensors y no se han publicado datos de parámetros totales ni de longitud de contexto.

Su relevancia radica en el enfoque de auto-reparación iterativa aplicado a text-to-CAD: en lugar de generar un script de una sola pasada, el modelo actúa como reparador dentro de un bucle de diagnóstico con un gestor de especificaciones complementario (ProCAD-spec-manager). Los resultados publicados muestran reducciones notables de error Chamfer en el subgrupo conflict_k2 (de 1,2999 a 0,2243, factor 5,80) aunque el rendimiento global en el conjunto completo de 2.469 muestras es mixto frente al checkpoint congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (etiqueta qwen2 en safetensors; tags qwen2.5), adaptado con QLoRA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el entrenamiento usa QLoRA, pero no se documentan cuantizaciones publicadas para inferencia) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de BBexist/ProCAD-coder, un checkpoint de la familia Qwen2/Qwen2.5 especializado en generación de código CadQuery. Sobre él se aplica un ajuste fino de segunda etapa con QLoRA, entrenado con un conjunto de 7.418 trayectorias de reparación condicionadas por especificación que combinan diagnósticos de nivel L1 (análisis sintáctico del AST) y L2 (validación geométrica B-rep con OpenCASCADE). El conjunto de validación tiene 343 muestras y el autor reporta un solapamiento nulo con el test (test_overlap = 0).

La pérdida de evaluación final es 0,0511, frente a 1,1831 del checkpoint ProCAD-coder congelado, lo que supone una reducción del 95,7 %. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el esquema de auto-reparación en bucle: el modelo recibe la especificación original junto con el diagnóstico del fallo y produce una corrección, apoyándose en un modelo compañero (ProCAD-spec-manager) que gestiona la especificación.

## Capacidades

- Generación de código CadQuery a partir de especificaciones textuales (text-to-CAD).
- Reparación automática de scripts CAD que fallan en validación sintáctica (L1 AST) o geométrica (L2 OCCT B-rep).
- Razonamiento iterativo multi-paso dentro de un bucle de diagnóstico y corrección (self-repair).
- Condicionamiento por especificación gestionada externamente mediante el modelo compañero ProCAD-spec-manager.
- Generación de código en el dominio de Python/CadQuery; no se documentan capacidades generales de código fuera de este dominio.
- Soporte de tool calling, function calling, agentes generales, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Reparación automática de scripts CAD en pipelines de diseño generativo: el modelo recibe el script CadQuery fallido junto con el error de AST o de OpenCASCADE y devuelve una versión corregida, integrándose en un bucle iterativo hasta que la geometría valida.
- Asistente de diseño paramétrico en herramientas internas: a partir de una especificación textual de una pieza, el modelo genera el script CadQuery inicial y, si falla, lo repara en pasos sucesivos apoyándose en el gestor de especificaciones.
- Validación y limpieza de datasets CAD existentes: dado un corpus de scripts con errores conocidos, el modelo puede generar pares (script defectuoso, script corregido) para aumentar datos de entrenamiento o auditar calidad.
- Generación de código CAD en entornos de ingeniería con requisitos de trazabilidad: al estar bajo Apache 2.0, puede desplegarse en infraestructura propia sin restricciones de uso comercial, con el modelo compañero ProCAD-spec-manager gestionando las especificaciones.
- Automatización de corrección en editores CAD basados en texto: el modelo actúa como backend de un botón "reparar" que diagnostica el fallo L1/L2 y propone una corrección manteniendo la especificación original.
- Investigación en text-to-CAD con auto-reparación: el modelo sirve como componente reparador en arquitecturas de tres agentes (clarificador, generador y reparador), escenario en el que el autor reporta mejoras en el subgrupo conflict_k2.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test completo de 2.469 muestras (protocolo Gold-Answer, error Chamfer medio × 10⁻³, menor es mejor):

| Grupo | N | ProCAD-clarifier original → ProCAD-coder congelado | Tres agentes → ProCAD-coder congelado | Tres agentes → ProCAD-spec-repair-coder |
|---|---:|---:|---:|---:|
| conflict_k2 | 90 | 1,2999 | 0,4963 | 0,2243 (5,80× menor error) |
| conflict_k1 | 314 | 0,4927 | 0,2186 | 0,2439 |
| underspec_k1 | 427 | 0,3069 | 0,2404 | 0,7445 |
| underspec_k2 | 638 | 0,5934 | 0,3253 | 0,5981 |
| FULL_2469 | 2.469 | 0,3465 | 0,2017 | 0,3520 (Med 0,0740, ExecOK 99,4 %) |

Lectura de los datos: el modelo mejora claramente en conflict_k2 (0,2243 frente a 0,4963 del checkpoint congelado en el mismo pipeline de tres agentes) pero empeora en underspec_k1 (0,7445 frente a 0,2404) y en el agregado FULL_2469 (0,3520 frente a 0,2017). La tasa de ejecución correcta (ExecOK) es del 99,4 %. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 15,2 GB en safetensors, pero el autor advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI). Al ser un checkpoint safetensors de la familia Qwen2, en principio es compatible con los runners estándar de transformers, pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento CAD (FULL_2469, CD × 10⁻³) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProCAD-spec-repair-coder | no disponible | no disponible | 0,3520 (ExecOK 99,4 %) | Apache 2.0 | Hugging Face (isa407-procad) |
| BBexist/ProCAD-coder | no disponible | no disponible | 0,2017 en pipeline de tres agentes | no disponible | Hugging Face (BBexist) |
| ProCAD-clarifier | no disponible | no disponible | 0,3465 | no disponible | Hugging Face (BBexist) |
| ProCAD-spec-manager | no disponible | no disponible | no disponible | no disponible | Hugging Face (isa407-procad) |

La comparativa se limita a los modelos de la misma familia ProCAD referenciados en la model card. No se dispone de datos para comparar con alternativas externas de text-to-CAD.

## Limitaciones y advertencias

- Rendimiento mixto: aunque mejora en conflict_k2, empeora en underspec_k1 (0,7445 frente a 0,2404) y en el agregado FULL_2469 (0,3520 frente a 0,2017) respecto al checkpoint congelado en el mismo pipeline. No debe asumirse una mejora universal.
- Dependencia de un pipeline de tres agentes y de un modelo compañero (ProCAD-spec-manager): los resultados publicados corresponden a ese contexto, no a uso aislado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; al generar código CAD, una salida plausible sintácticamente puede fallar en validación geométrica L2, por lo que se recomienda validar siempre con OpenCASCADE.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base BBexist/ProCAD-coder tiene licencia no disponible en la información proporcionada; conviene verificar la cadena de licencias antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; el modelo no ha sido validado por la comunidad.
- La fecha de creación (2026-12-17) y el tamaño del repositorio (15,2 GB) no permiten inferir parámetros ni requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isa407-procad/ProCAD-spec-repair-coder
- Modelo base: https://huggingface.co/BBexist/ProCAD-coder
- Modelo compañero (Spec Manager): https://huggingface.co/isa407-procad/ProCAD-spec-manager
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
