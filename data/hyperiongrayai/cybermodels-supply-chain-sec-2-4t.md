# HyperionGrayAI/cybermodels-supply-chain-sec-2.4t

## Resumen

HyperionGrayAI/cybermodels-supply-chain-sec-2.4t (v0.4) es un adaptador LoRA de PEFT publicado por Hyperion Gray sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, orientado a conocimiento tecnico de seguridad defensiva y, en concreto, a la seguridad de la cadena de suministro de software (SBOM, SLSA, firma sin clave con Sigstore/Cosign, mitigacion de dependency confusion y endurecimiento de runners de CI/CD). No es un modelo completo, sino un adaptador de rango 8 sobre la cabeza `lm_head` que se aplica al modelo base; el repositorio incluye `adapter_model.safetensors`, `adapter_config.json`, un indice offline de referencia en SQLite FTS5 (`references.sqlite`), resultados de evaluacion y metadatos de procedencia.

El adaptador se ha entrenado con una tecnica denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin GPU basada en MeZO (zeroth-order optimization) con aceleracion VNNI sobre pTPU, y una adaptacion dispersa de rango 8 en `lm_head`. El autor declara ausencia de fuga de pasajes entre los splits de entrenamiento y de evaluacion, y publica una evaluacion held-out en dos condiciones (sin recuperacion y con recuperacion FTS5).

Su relevancia actual es acotada pero interesante para quien investigue tecnicas de ajuste fino sin GPU o especializacion vertical de modelos de lenguaje en dominios de seguridad. El modelo esta en ingles, con licencia Apache 2.0, cero descargas y cero likes en el momento de la consulta, y el tamano del repositorio aparece como 0.0 GB, lo que sugiere que los artefactos declarados no estan realmente presentes o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | No disponible (el repositorio contiene un adaptador, no un modelo completo; el nombre sugiere un base de 2.4T, dato no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT); incluye `references.sqlite` (indice FTS5) y `eval/scores.json` |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador PEFT de tipo LoRA, no un modelo completo. La model card indica que se trata de una adaptacion dispersa de rango 8 sobre `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`. El entrenamiento se realizo, segun el autor, con "GPUless native averaged MeZO + pTPU VNNI": optimizacion de orden cero (MeZO) que evita el calculo de gradientes completos, combinada con instrucciones VNNI sobre pTPU, lo que permite ajustar el modelo sin GPU dedicada. El autor afirma que no hubo fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion held-out.

El dominio de especializacion es estrictamente defensivo: seguridad de la cadena de suministro de software, SBOM (CycloneDX y SPDX), SLSA y procedencia, firma sin clave con Sigstore/Cosign, mitigacion de dependency confusion y endurecimiento de runners de CI/CD. El repositorio incluye un indice offline SQLite FTS5 (`references.sqlite`) que se usa en la condicion de evaluacion con recuperacion (`test-rag`), lo que indica que el flujo previsto combina el adaptador con recuperacion documental local. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre seguridad defensiva y sistemas, con enfasis en cadena de suministro de software.
- Conocimiento tecnico especifico de SLSA, procedencia, SBOM CycloneDX/SPDX, Sigstore/Cosign y dependency confusion.
- Integracion con recuperacion documental local mediante el indice SQLite FTS5 incluido (`references.sqlite`), que mejora sustancialmente la precision segun la evaluacion del autor.
- Ajuste fino ligero y desplegable sobre el modelo base mediante PEFT, sin necesidad de redistribuir pesos completos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma.

## Casos de uso

- Asistente de consulta sobre SLSA y procedencia en pipelines: el adaptador, combinado con el indice FTS5 de referencias, responde preguntas sobre niveles SLSA y generacion de atestaciones de procedencia en un flujo de CI/CD. La evaluacion con recuperacion alcanza un 92.60 % de Top-1, lo que lo hace adecuado para consulta documental asistida.
- Revision de configuraciones de firma sin clave: puede orientar sobre el uso de Sigstore/Cosign en la firma de artefactos y la verificacion de identidades en despliegues. Su especializacion reduce respuestas genericas frente a un modelo base sin ajustar.
- Auditoria de SBOM: ayuda a interpretar y generar borradores de SBOM en formato CycloneDX o SPDX, y a explicar diferencias entre ambos formatos en un contexto de cumplimiento.
- Endurecimiento de runners de CI/CD: sirve como base para un asistente interno que sugiera practicas de aislamiento, permisos minimos y controles de red en runners autoalojados.
- Mitigacion de dependency confusion: puede explicar patrones de ataque y contramedidas (namespaces, scopes, registros privados) en documentacion tecnica interna o formacion de equipos.
- Formacion y concienciacion en seguridad: genera material de referencia en ingles sobre cadena de suministro para equipos de desarrollo, apoyandose en el indice de referencias para mantener respuestas ancladas a fuentes.
- Evaluacion de tecnicas de ajuste sin GPU: el propio adaptador es un caso de estudio reproducible de MeZO con adaptacion dispersa de rango 8 en `lm_head`, util para investigar optimizacion de orden cero en entornos sin acelerador.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out sin fuga de pasajes entre entrenamiento y test, en dos condiciones:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1934 | 40.90% | 40.18% | 3.036 | 3.029 |
| Con recuperacion FTS5 (`test-rag`) | 2608 | 92.33% | 92.60% | 0.558 | 0.457 |

Lectura de los datos: sin recuperacion, el adaptador no mejora el Top-1 del base (40.18 % frente a 40.90 %) y solo reduce ligeramente la NLL (3.029 frente a 3.036). Con recuperacion FTS5, el adaptador mejora marginalmente el Top-1 (92.60 % frente a 92.33 %) y reduce la NLL de forma mas apreciable (0.457 frente a 0.558). Es decir, el beneficio del adaptador aparece principalmente cuando se combina con el indice de referencias, no de forma aislada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA sobre un modelo base cuyo tamano no se detalla, no puede estimarse con rigor; el nombre del base sugiere 2.4T de parametros, lo que implicaria requisitos muy elevados si se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (carga mediante `peft` sobre el modelo base); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento se realizo sin GPU ("GPUless"), pero la inferencia del modelo base requiere el hardware que exija dicho base, no especificado.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: el modelo es un adaptador LoRA especifico de dominio sobre un base no documentado en la informacion proporcionada, y no se han publicado benchmarks estandar comparables. Como referencia cualitativa:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-supply-chain-sec-2.4t | LoRA PEFT sobre base no confirmado | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de seguridad especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere el modelo base `hyperiongray/qwennifer-flash-2.4t` para funcionar, y no se documenta su disponibilidad ni sus requisitos.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los artefactos declarados (`adapter_model.safetensors`, `references.sqlite`, `eval/scores.json`) podrian no estar presentes o ser de tamano despreciable; conviene verificar antes de usarlo.
- Sin recuperacion FTS5, el adaptador no supera al base en Top-1 (40.18 % frente a 40.90 %); su valor practico depende del indice de referencias incluido.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Dominio muy restringido a seguridad defensiva de cadena de suministro; fuera de ese ambito el comportamiento no esta evaluado y el riesgo de alucinacion es el propio del modelo base.
- No se documentan mecanismos de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin capas adicionales.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse tambien las condiciones del modelo base, no detalladas.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.
- La evaluacion publicada es del propio autor y de tamano reducido (1934 y 2608 tokens), por lo que la significacion estadistica es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-supply-chain-sec-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base referenciado (no verificado): `hyperiongray/qwennifer-flash-2.4t`
