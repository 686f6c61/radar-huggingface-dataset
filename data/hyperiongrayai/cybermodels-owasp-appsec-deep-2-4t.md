# HyperionGrayAI/cybermodels-owasp-appsec-deep-2.4t

## Resumen

HyperionGrayAI/cybermodels-owasp-appsec-deep-2.4t (v0.4) es un adaptador LoRA de especializacion en seguridad defensiva de aplicaciones web, publicado por Hyperion Gray. No es un modelo completo, sino un PEFT (rank-8, adaptacion dispersa de `lm_head`) que se aplica sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. Su tematica concreta es la guia OWASP Web Security Testing Guide (WSTG) y la defensa de aplicaciones web: autenticacion, sesiones, control de acceso, remediacion de inyeccion/SSRF/XXE y endurecimiento de CSP/CORS.

El adaptador se entreno con una tecnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", orientada a reducir requisitos de GPU durante el entrenamiento. El repositorio incluye, ademas del adaptador, un indice SQLite FTS5 offline de referencias, puntuaciones de evaluacion sobre un conjunto held-out y metadatos de procedencia.

Su relevancia es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, y no sustituye a un modelo generalista. Su interes radica en el enfoque metodologico (entrenamiento sin GPU, evaluacion con y sin recuperacion) y en la aplicacion concreta a conocimiento de seguridad defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptacion dispersa de `lm_head` con rank 8 |
| Parametros totales | No disponible (solo se publica el adaptador, no el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 sobre `hyperiongray/qwennifer-flash-2.4t`, con adaptacion dispersa de la capa `lm_head`. La arquitectura subyacente del modelo base (transformer o hibrida) no se detalla en la informacion disponible. El autor declara el uso de "GPUless native averaged MeZO + pTPU VNNI" como metodo de entrenamiento, lo que sugiere optimizacion sin gradientes tipo MeZO combinada con instrucciones VNNI en CPU (pTPU), pero no se aportan hiperparametros, numero de tokens de entrenamiento ni composicion del dataset.

El repositorio incluye un indice SQLite FTS5 offline (`references.sqlite`) que actua como base de recuperacion para un flujo RAG, y se enfatiza que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion held-out. No se menciona RLHF, DPO ni tecnicas de alineamiento adicionales.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento tecnico de seguridad defensiva.
- Cobertura tematica de OWASP WSTG: autenticacion, gestion de sesiones, control de acceso, remediacion de inyeccion, SSRF y XXE, y endurecimiento de CSP/CORS.
- Integracion con recuperacion (RAG) mediante el indice FTS5 incluido, que mejora notablemente la precision en la evaluacion held-out.
- Especializacion en conocimiento de ingenieria de sistemas y defensa, con alcance declarado estrictamente defensivo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Revision de codigo con foco en seguridad: el adaptador puede usarse como asistente que, dado un fragmento de codigo web, senale riesgos de inyeccion, SSRF o XXE y proponga remediacion concreta alineada con OWASP.
- Generacion de checklists de pruebas de seguridad: a partir de una descripcion de aplicacion, el modelo puede producir una lista de verificacion basada en WSTG para autenticacion, sesiones y control de acceso.
- Endurecimiento de cabeceras HTTP: el modelo puede recomendar politicas de CSP y CORS ajustadas a un contexto dado, apoyandose en el indice de referencias incluido.
- Asistencia en formacion interna: como base para un chatbot de consulta sobre buenas practicas defensivas, con recuperacion sobre `references.sqlite` para reducir alucinaciones.
- Apoyo a pipelines de analisis estatico: el adaptador puede enriquecer alertas de SAST con explicaciones y remediaciones en lenguaje natural, integrado en un flujo RAG.
- Documentacion de arquitectura segura: generacion de notas tecnicas sobre gestion de sesiones y control de acceso para equipos de desarrollo, siempre con revision humana.
- Evaluacion comparativa de metodologias de entrenamiento sin GPU: el repositorio sirve como referencia reproducible para investigar MeZO y adaptadores LoRA de bajo coste.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out con y sin recuperacion FTS5:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2053 | 46.13% | 45.20% | 2.797 | 2.736 |
| Con recuperacion FTS5 (`test-rag`) | 2846 | 90.02% | 90.76% | 0.681 | 0.546 |

Lectura: sin recuperacion, el adaptador no mejora la precision top-1 del modelo base (45.20% frente a 46.13%), aunque si reduce la NLL (2.736 frente a 2.797). Con recuperacion FTS5, el adaptador mejora ligeramente la top-1 (90.76% frente a 90.02%) y reduce de forma apreciable la NLL (0.546 frente a 0.681). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `qwennifer-flash-2.4t`, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponibles. El autor enfatiza el entrenamiento "GPUless" con pTPU VNNI, pero no especifica requisitos de inferencia.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo base, requiere cargar primero el base y aplicar el adaptador con la libreria `peft`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de seguridad defensiva sobre modelos base de gran tamano).

## Limitaciones y advertencias

- El adaptador no mejora la precision top-1 sin recuperacion; su rendimiento depende criticamente del flujo RAG con el indice FTS5 incluido.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El modelo base es de terceros y no se documentan sus dimensiones, contexto ni licencia especifica mas alla de la del adaptador (Apache-2.0).
- Riesgo de alucinacion en recomendaciones de seguridad: aunque el autor declara alcance estrictamente defensivo, no se documentan filtros de contenido ni evaluaciones de seguridad adversarial.
- Repositorio con cero descargas y cero likes; no hay evidencia de uso en produccion ni de validacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y terminos del modelo base antes de desplegar.
- El metodo de entrenamiento (MeZO, pTPU VNNI) no esta acompanado de detalles reproducibles en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-owasp-appsec-deep-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
