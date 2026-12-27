# dimitarpg13/semsimula-parflm-multixi

## Resumen

`semsimula-parflm-multixi` (Multi-Xi PARFLM, *Property-Attractive-Repulsive Force Language Model*) es un modelo de lenguaje autorregresivo de arquitectura no transformer, desarrollado por Dimitar P. Gueorguiev (investigador independiente) dentro del marco *Semantic Simulation*. En lugar de autoatención, el modelo trata la evolución de los estados ocultos como un sistema físico conservativo: define una energía potencial escalar y avanza los estados mediante integración numérica de Stormer-Verlet amortiguado, aplicando fuerzas obtenidas como gradiente negativo de dicha energía.

La variante Multi-Xi combina dos extensiones del SPLM base: ocho canales de media móvil exponencial causal (K-EMA) que dan al potencial de cuerpo único una representación multirresolución del pasado, y un potencial de pares con enrutamiento disperso top-k mediante Gumbel-softmax, que mantiene el coste en O(Tk) en lugar de O(T²). El modelo tiene 17.632.215 parámetros, 8 pasos de integración, dimensión oculta de 256 y está entrenado sobre el corpus en inglés `roneneldan/TinyStories`.

Es relevante como evidencia empírica de que un modelo de lenguaje sin atención puede alcanzar 12,06 de perplejidad en la validación de TinyStories, una mejora de 2,6 puntos frente al SPLM Multi-Xi sin interacciones de pares. Su valor es principalmente de investigación: explora alternativas geométricas a la atención en modelos de lenguaje de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, libre de atencion; modelo de lenguaje conservativo basado en energia con potencial escalar, fuerzas de pares y pasos de Stormer-Verlet amortiguado (integracion riemanniana/geodesica) |
| Parametros totales | 17.632.215 |
| Parametros activos | no disponible (no es MoE; utiliza enrutamiento disperso top-k=8 sobre pares de tokens) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos de PyTorch (`library_name: pytorch`); no se indica safetensors ni GGUF en la informacion disponible |

## Arquitectura y entrenamiento

La arquitectura procesa la secuencia con embeddings más codificación posicional y aplica 8 pasos de integración (L=8). En cada paso calcula K=8 canales de media móvil exponencial causal con alfas inicializados en escala logarítmica, evalúa un potencial de cuerpo único V_θ implementado como MLP de 3 capas con dimensión oculta 1024 sobre la concatenación de los canales ξ y el estado oculto h, y añade términos de pares V_φ(h_t, h_s) de tipo `structural_competitive` con dimensión oculta 128. La selección de pares usa un `score_head` con Gumbel-softmax y top-k=8, con temperatura τ annealed de 1,0 a 0,1.

La energía total por token es U_t = V_θ(ξ_t, h_t) + Σ_{s<t} m_{ts}·V_φ(h_t, h_s), y la fuerza conservativa f_t = -∇_{h_t} U_t se obtiene por autograd. La actualización emplea un paso de Verlet de posición con amortiguamiento γ=0,30, masa derivada de una tabla de log-frecuencias congelada (`logfreq`, sorpresa congelada), LayerNorm sobre h y logits mediante embeddings atados (h @ E^T). El autor advierte que el amortiguamiento efectivo medido es menor que el valor almacenado, y que la contribución exacta de la LayerNorm a ese efecto no se ha medido en este modelo.

Los datos de entrenamiento proceden de `roneneldan/TinyStories` (inglés). No se especifica en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. El repositorio ocupa 0,1 GB.

## Capacidades

- Generacion de texto autorregresiva en ingles sobre el dominio de historias cortas infantiles.
- Modelado de lenguaje con perplexity de validacion de 12,06 en TinyStories.
- Resumen multirresolucion del contexto mediante 8 canales K-EMA causales.
- Interacciones explicitas entre pares de tokens con enrutamiento disperso top-k=8.
- Inferencia en modo de investigacion con codigo PyTorch del repositorio del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: formulacion fisica conservativa (fuerzas derivadas de potencial escalar), libre de atencion; no se documentan modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion academica sobre alternativas a la atencion: permite reproducir y extender el marco Semantic Simulation para comparar modelos conservativos con transformers de tamano similar en TinyStories.
- Experimentos de interpretabilidad fisica: al definir una energia potencial U_t y fuerzas f_t = -∇U_t, se pueden analizar trayectorias de estados ocultos y conservacion de energia en lugar de mapas de atencion.
- Generacion de microhistorias en ingles: el modelo esta entrenado en TinyStories y puede generar cuentos cortos simples con vocabulario y sintaxis limitados.
- Prototipado de arquitecturas eficientes: el enrutamiento top-k=8 ofrece un coste O(Tk) que sirve como banco de pruebas para esquemas de interaccion dispersa en modelos pequenos.
- Evaluacion de metodos de integracion: el uso de Stormer-Verlet amortiguado permite estudiar estabilidad numerica y efectos de la LayerNorm sobre la dinamica.
- Ensayos de destilacion o inicializacion: su tamano de 17,6 M de parametros facilita experimentos de inicializacion o comparacion en entornos de un solo GPU.
- Formacion docente y demostraciones: ilustra de forma concreta como sustituir la autoatencion por mecanicas lagrangianas en un modelo ejecutable en hardware modesto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Tarea | Dataset (split) | Metrica | Valor |
|---|---|---|---|---|
| semsimula-parflm-multixi | text-generation | TinyStories (validation) | Perplexity | 12,06 |

El autor indica una mejora de 2,6 PPL respecto al SPLM Multi-Xi sin interacciones de pares. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 17,6 M de parametros en precision de 32 bits, los pesos ocupan aproximadamente 70 MB, pero los pasos de integracion con autograd sobre V_θ y V_φ pueden elevar el consumo.
- GPU recomendadas: no especificadas. Por tamano, el modelo cabe en GPU consumer de gama media (por ejemplo, RTX 3060, RTX 4070 o RTX 4090).
- Cabe en GPU consumer: si, dada su escala; no hay mediciones publicadas.
- Opciones de despliegue: `library_name: pytorch`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. No hay pesos GGUF ni safetensors en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible con modelos de la misma categoria (modelos de lenguaje conservativos, libres de atencion). Como referencia de tamano, los modelos del ecosistema TinyStories suelen situarse en el rango de 1-30 M de parametros, pero no hay datos verificados que permitan una comparativa rigurosa dentro de esta ficha.

| Modelo | Parametros | Contexto | Perplexity (TinyStories validation) | Licencia |
|---|---|---|---|---|
| semsimula-parflm-multixi | 17.632.215 | no disponible | 12,06 | CC-BY-4.0 |
| SPLM Multi-Xi (referencia del autor) | no disponible | no disponible | 14,66 (derivado de la mejora de 2,6 PPL) | no disponible |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y en el dominio TinyStories; la generalizacion a otros dominios o idiomas no esta documentada.
- La perplexity de 12,06 es un resultado declarado por el autor y marcado como no verificado.
- Riesgo de alucinacion no cuantificado; al ser un modelo pequeno entrenado en historias simples, su coherencia fuera de dominio sera limitada.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- No hay informacion sobre cuantizacion, formatos de despliegue ni benchmarks estandar (MMLU, HumanEval, GSM8K).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos antes de incorporarlo a producto.
- El autor advierte de que el amortiguamiento efectivo no coincide con el valor almacenado (γ=0,30) y de que la contribucion de la LayerNorm a la dinamica no se ha medido en este modelo, lo que afecta a la reproducibilidad de experimentos fisicos.
- Se trata de un modelo de investigacion (`research`), sin garantias de robustez en produccion ni mantenimiento continuado documentado.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi
- Paper (Semantic Simulation): https://doi.org/10.5281/zenodo.19712427
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Codigo del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/parf/model_parf_multixi.py
- Nota sobre amortiguamiento y LayerNorm: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
