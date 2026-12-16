# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_955ca157

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados por bisectgroup, orientados a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_5m_smiles_gpe_955ca157`, emplea una arquitectura Qwen3 de aproximadamente 4,92 millones de parametros y esta disenado para tareas de generacion molecular condicionada, segun sugiere el sufijo `gpe` del identificador.

El modelo se entrena bajo maximal-update parameterization (muP) con una anchura base de 384 y una anchura de modelo (`d_model`) de 192, lo que implica un factor de escala de lectura de logits de 2. Esta peculiaridad es critica: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, sino que debe cargarse mediante la utilidad `load_novomolgen`, que instala el hook de escalado automaticamente.

Su relevancia practica radica en que ofrece un modelo quimico pequeno (menos de 5 millones de parametros) y con licencia Apache 2.0, apto para despliegue en entornos con recursos muy limitados o para experimentacion rapida en generacion de moleculas dentro de pipelines de descubrimiento de farmacos y diseno molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen3) |
| Parametros totales | 4.922.304 (aproximadamente 4,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de la familia Qwen3, con `d_model = 192` y un total de 4.922.304 parametros. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que conlleva un factor de escala de logits de `logit_mult = 384 / 192 = 2`. Este factor debe aplicarse obligatoriamente en la lectura de logits para que la temperatura efectiva sea correcta; la utilidad `load_novomolgen` del repositorio instala automaticamente el hook correspondiente.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `smiles` indica que el modelo opera sobre representaciones SMILES de moleculas, y `gpe` sugiere una variante de generacion condicionada (posiblemente guided/conditional generation), aunque no se detalla en la model card.

## Capacidades

- Generacion de cadenas SMILES correspondientes a moleculas quimicas.
- Generacion condicionada (segun el sufijo `gpe` del identificador, sin detalle adicional).
- Modelado de lenguaje de dominio quimico bajo arquitectura Qwen3.
- Compatibilidad con la libreria `transformers` y con text-generation-inference (tag `text-generation-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta soporte multilingue de lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para alimentar cribados virtuales o pipelines de docking, gracias a su tamano reducido que permite generar lotes grandes en hardware modesto.
- Filtrado y enriquecimiento de librerias quimicas: dado un conjunto de moleculas existentes, el modelo puede generar analogos plausibles para ampliar el espacio quimico explorado en proyectos de optimizacion de leads.
- Experimentacion academica en modelado de lenguaje quimico: con menos de 5 M de parametros y licencia Apache 2.0, es adecuado para reproducir experimentos de muP y estudiar el escalado en dominios cientificos.
- Prototipado rapido en entornos sin GPU: su tamano permite ejecutarlo en CPU o en GPU consumer de gama baja para validar pipelines de generacion molecular antes de escalar a modelos mayores.
- Generacion condicionada de moleculas con propiedades objetivo: si el sufijo `gpe` corresponde a generacion guiada, podria usarse para proponer estructuras sesgadas hacia ciertas propiedades, integrándose en bucles de optimizacion molecular.
- Servicio de generacion via TGI o endpoints compatibles: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como microservicio HTTP para consumo desde aplicaciones de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en precision completa (4,9 M de parametros en fp32 equivalen a unos 20 MB de pesos); el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU moderna es sobrada; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) con enorme margen.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), text-generation-inference (tag oficial), endpoints compatibles; llama.cpp/Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia muy baja incluso en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada con modelos comparables en la informacion proporcionada. Como referencia estructural, la familia NovoMolGen incluye otros checkpoints con distintos tamanos y variantes (segun el identificador `qwen3_5m_smiles_gpe`), pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 2`; hacerlo produce temperaturas efectivas incorrectas y muestras de baja calidad.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio quimico entrenado sobre SMILES, heredara los sesgos de la distribucion de moleculas del dataset de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente inestables o no sintetizables; se recomienda validacion con RDKit u otras herramientas antes de uso en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta pensado para lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, verificar la procedencia de los datos de entrenamiento para usos regulados.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_955ca157
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
