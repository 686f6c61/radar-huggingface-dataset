# HyperionGrayAI/cybermodels-threat-modeling-arch-2.4t

## Resumen

HyperionGrayAI/cybermodels-threat-modeling-arch-2.4t (v0.4) es un adaptador LoRA de especialidad en seguridad defensiva y arquitectura de sistemas seguros, publicado por Hyperion Gray. No es un modelo base completo, sino un PEFT de rango 8 sobre el modelo `hyperiongray/qwennifer-flash-2.4t`, orientado a tareas de modelado de amenazas (STRIDE/LINDDUN), verificacion de fronteras de confianza, diseno fail-closed, contencion de radio de impacto y revisiones de arquitectura frente a NIST CSF 2.0 y NIST 800-53.

Su relevancia radica en el metodo de entrenamiento declarado: "GPUless native averaged MeZO + pTPU VNNI" con adaptacion dispersa del `lm_head`, sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El autor reporta mejoras marginales sobre la base en evaluacion cerrada y mejoras claras (NLL de 0,570 a 0,452; top-1 de 92,08% a 92,44%) cuando se combina con recuperacion FTS5 sobre un indice SQLite empaquetado junto al adaptador.

El alcance declarado es estrictamente defensivo y de ingenieria de sistemas; el modelo esta etiquetado solo en ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 8 con adaptacion dispersa del `lm_head`, sobre el modelo base `hyperiongray/qwennifer-flash-2.4t` |
| Parametros totales | No disponible (el adaptador es un PEFT; el numero de parametros del modelo base no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) mas `adapter_config.json`; indice de referencia SQLite FTS5 (`references.sqlite`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 disenado para inyectarse en el modelo base `hyperiongray/qwennifer-flash-2.4t`. El autor describe el entrenamiento como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de primer orden (MeZO, Zero-Order Optimization) ejecutada sobre pTPU con instrucciones VNNI, junto con una adaptacion dispersa de la capa `lm_head`. El ajuste se centra en conocimiento tecnico de seguridad defensiva y arquitectura segura, con la restriccion declarada de que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion ("zero train/test passage leakage").

El paquete incluye, ademas del adaptador, un indice de recuperacion offline en SQLite FTS5 (`references.sqlite`) y los artefactos de procedencia (`eval/scores.json`, `release.json`). El flujo previsto es de generacion aumentada por recuperacion (RAG) local con FTS5: los datos de evaluacion muestran que el adaptador apenas cambia el rendimiento en modo cerrado (top-1 de 41,78% en base frente a 40,82% con LoRA sobre 2293 tokens), pero mejora la NLL cuando se le proporciona contexto recuperado (0,570 en base frente a 0,452 con LoRA sobre 3070 tokens, con top-1 de 92,08% frente a 92,44%). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico especializado en seguridad defensiva y arquitectura de sistemas.
- Modelado de amenazas sistematico con metodologias STRIDE y LINDDUN.
- Verificacion de fronteras de confianza (trust boundaries) y revision de diseno fail-closed.
- Analisis de contencion de radio de impacto (blast-radius containment).
- Revisiones de arquitectura alineadas con NIST CSF 2.0 y NIST 800-53.
- Generacion aumentada por recuperacion mediante indice FTS5 local incluido en el repositorio.
- Capacidad multilingue: limitada al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo de razonamiento extendido (thinking), vision o audio: no disponible.

## Casos de uso

- Revision de arquitectura de un sistema nuevo: el modelo, alimentado con la descripcion del sistema y el indice FTS5 de referencias, puede generar un analisis STRIDE por componente y enumerar fronteras de confianza, aprovechando la mejora de NLL observada en modo RAG (0,452 frente a 0,570 de la base).
- Auditoria de cumplimiento NIST CSF 2.0 / 800-53: sirve como asistente para mapear controles tecnicos de una arquitectura a las funciones y categorias del marco, con recuperacion de pasajes normativos desde `references.sqlite`.
- Documentacion de diseno fail-closed: el modelo puede redactar secciones de justificacion de decisiones de diseno seguro (por ejemplo, comportamiento ante fallo de autenticacion o de red) para incorporar a documentos de arquitectura.
- Analisis de radio de impacto de una brecha: dado un componente comprometido, el modelo puede razonar sobre los limites de contencion y los sistemas alcanzables, apoyandose en el contexto recuperado del indice.
- Formacion interna de equipos de desarrollo: generacion de cuestionarios y checklists de modelado de amenazas para revisiones de diseno en fases tempranas.
- Asistente de segunda opinion en revisiones de codigo de infraestructura: integrado en un pipeline de revision, puede senalar ausencias de validacion de fronteras o de controles de fallo seguro en configuraciones y manifiestos.
- Base para un asistente RAG local sin GPU: el formato PEFT y el indice FTS5 permiten desplegar un asistente de seguridad en entornos con recursos limitados, dado el enfoque "GPUless" declarado para el entrenamiento.

## Benchmarks y rendimiento

Evaluacion held-out reportada por el autor (sin fuga de pasajes entre entrenamiento y prueba):

| Condicion | Tokens | Base top-1 | LoRA top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2293 | 41,78% | 40,82% | 2,933 | 2,907 |
| Con recuperacion FTS5 (`test-rag`) | 3070 | 92,08% | 92,44% | 0,570 | 0,452 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un adaptador PEFT, los requisitos vienen determinados por el modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el formato PEFT (`adapter_model.safetensors` + `adapter_config.json`) es compatible con las librerias PEFT/Transformers; no se indican en la informacion disponible opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- El autor etiqueta el entrenamiento como "gpuless" y "ptpu", pero no se especifican requisitos de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de seguridad defensiva sobre modelos base de la familia qwennifer) ni datos de rendimiento de terceros.

## Limitaciones y advertencias

- Alcance restringido: el modelo esta entrenado exclusivamente para seguridad defensiva y arquitectura segura; no debe esperarse buen rendimiento en otras tareas.
- Solo ingles: la model card declara el idioma `en`; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Rendimiento en modo cerrado bajo: el top-1 sin recuperacion es del 40,82%, inferior al de la base (41,78%); el uso sin el indice FTS5 no esta recomendado por los propios datos del autor.
- Riesgo de alucinacion: como modelo generativo, puede producir referencias normativas o controles inexistentes; conviene verificar las citas contra el indice de referencias.
- Dependencia del indice FTS5 empaquetado: la mejora de rendimiento en RAG esta ligada a `references.sqlite`; sustituirlo por otro corpus invalida las cifras reportadas.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- Tamano del repositorio reportado como 0.0 GB: los artefactos pueden no estar completamente subidos o el dato es impreciso; conviene verificar antes de integrar.
- No se documentan sesgos conocidos, pero al ser un adaptador entrenado sobre un corpus tecnico en ingles, es previsible un sesgo hacia terminologia y marcos normativos estadounidenses (NIST).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-threat-modeling-arch-2.4t
- Dataset del equipo y catalogo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
