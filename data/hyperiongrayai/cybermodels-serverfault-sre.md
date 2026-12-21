# HyperionGrayAI/cybermodels-serverfault-sre

## Resumen

`HyperionGrayAI/cybermodels-serverfault-sre` (v0.3) es un adaptador LoRA de tipo PEFT desarrollado por Hyperion Gray sobre el modelo base `Qwen/Qwen3-Coder-Next`. Su proposito es actuar como especialista en conocimiento tecnico de seguridad defensiva y administracion de sistemas, entrenado sobre preguntas y respuestas de ServerFault (Linux networking, DNS, TLS, proxies inversos, systemd y operaciones SRE en produccion). No es un modelo completo: es un adaptador de rango 4 con adaptacion dispersa en `lm_head` que debe aplicarse sobre el modelo base.

El adaptador se entreno con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", que segun el autor permite entrenar sin GPU mediante MeZO (zeroth-order optimization) y aceleracion VNNI en pTPU. El repositorio incluye artefactos adicionales poco habituales en un LoRA: un indice SQLite FTS5 offline de referencias, resultados exactos de evaluacion en `eval/scores.json` y metadatos de procedencia en `release.json`.

Su relevancia radica en el enfoque de evaluacion con fuga cero entre particiones de entrenamiento y test, y en la combinacion de adaptacion LoRA con recuperacion FTS5 (RAG) para tareas de SRE. El modelo esta orientado exclusivamente a conocimiento defensivo y sistemas, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; rango 4 con adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se distribuye en este repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-Coder-Next, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`, `adapter_config.json`), mas `references.sqlite` (indice FTS5) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango 4 aplicado sobre `Qwen/Qwen3-Coder-Next`, con adaptacion dispersa especifica en la capa `lm_head`. El entrenamiento se realizo con "GPUless native averaged MeZO + pTPU VNNI": MeZO es un metodo de optimizacion de orden cero que evita el calculo de gradientes completos y reduce drasticamente los requisitos de memoria, mientras que pTPU VNNI se refiere a aceleracion con instrucciones VNNI (Vector Neural Network Instructions) en hardware pTPU. El autor declara explicitamente que no existe fuga de pasajes entre las particiones de entrenamiento y las de evaluacion held-out.

El dataset de entrenamiento procede de preguntas y respuestas de ServerFault con mayor numero de votos, centradas en networking de Linux, DNS, TLS, proxies inversos, systemd y operaciones SRE. El repositorio incluye un indice SQLite FTS5 offline (`references.sqlite`) que actua como base de recuperacion para el modo RAG. No se especifican en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplico RLHF o DPO. El alcance declarado es estrictamente defensivo: seguridad y conocimiento de ingenieria de sistemas.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre administracion de sistemas y redes (Linux, DNS, TLS, proxies inversos, systemd, SRE).
- Especializacion en seguridad defensiva y conocimiento de operaciones de produccion.
- Integracion con recuperacion aumentada (RAG) mediante el indice FTS5 offline incluido en el repositorio.
- Soporte de tool calling y function calling: no disponible (heredado del modelo base, no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (heredado del modelo base, no documentado).
- Capacidades multilingues: solo ingles segun el campo `language`.
- Modo thinking y etiquetas think: no disponible (no documentado en la model card).
- Vision y audio: no disponible.

## Casos de uso

- Asistente de operaciones SRE con RAG: combinando el adaptador con el indice `references.sqlite` se pueden responder consultas sobre configuracion de systemd, reglas de firewall o depuracion de DNS citando pasajes recuperados, lo que el autor demuestra con una tasa Top-1 del 90,91% en el modo `test-rag`.
- Documentacion tecnica interna de infraestructura: el adaptador puede generar explicaciones sobre TLS, proxies inversos y networking de Linux ajustadas al conocimiento de ServerFault para bases de conocimiento corporativas.
- Triaje de incidentes de red: para diagnosticar problemas de resolucion DNS, certificados TLS o configuracion de proxy, el modelo puede generar hipotesis y comandos de verificacion sobre el modelo base Qwen3-Coder-Next.
- Soporte a desarrolladores en pipelines de despliegue: integrado en herramientas de chat o CI/CD para consultar dudas operativas sobre systemd y configuracion de servidores.
- Formacion y onboarding de ingenieros: generacion de preguntas y respuestas de referencia sobre administracion de sistemas a partir del dominio ServerFault.
- Evaluacion de tecnicas de entrenamiento sin GPU: el repositorio sirve como caso reproducible de MeZO y pTPU VNNI con artefactos de evaluacion (`eval/scores.json`) y procedencia (`release.json`) para investigacion en eficiencia de entrenamiento.
- Filtrado y clasificacion de consultas defensivas: el adaptador puede orientar respuestas hacia conocimiento de seguridad defensiva, evitando contenido ofensivo fuera de alcance.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (fuga cero entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1267 | 48,62% | 48,38% | 2,753 | 2,757 |
| Con recuperacion FTS5 (`test-rag`) | 1662 | 90,37% | 90,91% | 0,507 | 0,494 |

Observacion: en modo cerrado el LoRA no mejora al base (ligeramente inferior en Top-1 y NLL); la mejora aparece en modo RAG, donde el LoRA pasa de 90,37% a 90,91% en Top-1 y de 0,507 a 0,494 en NLL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `Qwen/Qwen3-Coder-Next` y de su cuantizacion. El adaptador LoRA en si ocupa un espacio minimo (repo de 0,0 GB).
- GPU recomendadas: no disponible; el entrenamiento se realizo sin GPU (GPUless MeZO + pTPU VNNI), pero la inferencia requiere cargar el modelo base.
- Cabe en GPU consumer: no disponible; depende del modelo base y su cuantizacion.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros adaptadores o modelos especializados en seguridad defensiva o SRE. El unico punto de comparacion documentado es el propio modelo base (`Qwen/Qwen3-Coder-Next`) en la tabla de evaluacion held-out, donde el LoRA solo supera al base en el modo con recuperacion FTS5.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar `Qwen/Qwen3-Coder-Next` como base; sin el, no es utilizable.
- En modo cerrado (sin RAG) el LoRA no mejora al modelo base e incluso empeora ligeramente (48,38% frente a 48,62% Top-1; NLL 2,757 frente a 2,753).
- La ganancia principal depende del indice FTS5 (`references.sqlite`); sin el, el rendimiento cae al nivel del base.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Alcance restringido a seguridad defensiva y administracion de sistemas; el autor declara explicitamente este limite, por lo que puede rechazar o degradar respuestas fuera de dominio.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el conocimiento proviene de un conjunto limitado de Q&As de ServerFault.
- Sesgos conocidos: no disponibles en la model card; el dataset de origen (ServerFault) puede sesgar hacia practicas y configuraciones populares en esa comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3-Coder-Next` antes de produccion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documentan soporte de tool calling, agentes, modo thinking ni vision; no deben asumirse en produccion sin verificacion sobre el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-serverfault-sre
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
