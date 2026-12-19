# namuguru/graft-maple-1b-skew-2k

## Resumen

`namuguru/graft-maple-1b-skew-2k` es un artefacto publicado en Hugging Face por el usuario `namuguru` que, por sus etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`), corresponde a un crosscoder o autoencoder disperso entrenado sobre las activaciones de un modelo base de aproximadamente 1.000 millones de parámetros (el sufijo `1b` del identificador). No es, por tanto, un modelo generativo de lenguaje, sino una herramienta de interpretabilidad mecanicista pensada para descomponer representaciones internas y estudiar dinámicas de entrenamiento. El repositorio ocupa 2,3 GB y está asociado al conjunto de datos `namuguru/canopy-crosscoder`.

La relevancia de este tipo de artefactos radica en que permiten auditar qué características aprenden las redes neuronales y cómo evolucionan durante el entrenamiento, un área activa de investigación en seguridad y alineamiento de IA. El sufijo `skew-2k` sugiere una configuración experimental concreta (posiblemente 2.000 características o pasos con alguna forma de sesgo o asimetría en el entrenamiento), pero la información pública disponible no detalla su significado exacto. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | no disponible (repo de 2,3 GB; probablemente safetensors o binarios de PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

Según las etiquetas del repositorio, el artefacto es un **crosscoder**, una variante de autoencoder disperso (SAE) que se entrena de forma conjunta sobre las activaciones de dos o más modelos o checkpoints para identificar características compartidas y específicas entre ellos. Este diseño se utiliza habitualmente para comparar representaciones entre modelos de distinta escala o entre distintas fases de entrenamiento, lo que encaja con la etiqueta `training-dynamics`.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (irrelevante en un SAE) ni innovaciones técnicas concretas más allá de lo que sugieren las etiquetas. El dataset asociado, `namuguru/canopy-crosscoder`, probablemente contiene las activaciones o los datos de entrenamiento del crosscoder, pero no se han publicado detalles en la información disponible. El sufijo `skew-2k` podría referirse a una configuración con 2.000 características latentes y algún tipo de sesgo (skew) en la distribución de activaciones, aunque esto es una inferencia no confirmada.

## Capacidades

- Descomposición de activaciones internas de un modelo base de ~1B parámetros en características interpretables (features).
- Análisis comparativo de representaciones entre checkpoints o modelos (crosscoder).
- Estudio de dinámicas de entrenamiento mediante el seguimiento de características a lo largo del entrenamiento.
- Extracción de características dispersas para experimentos de interpretabilidad mecanicista.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido habitual.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- **Auditoría de representaciones internas**: cargar el crosscoder junto con las activaciones del modelo base de ~1B parámetros para identificar qué características se activan ante entradas concretas, útil en investigación de seguridad y alineamiento.
- **Comparación entre checkpoints**: entrenar o aplicar el crosscoder sobre dos checkpoints del mismo modelo para aislar qué características aparecen o desaparecen durante el entrenamiento, permitiendo estudiar dinámicas de aprendizaje.
- **Investigación de características compartidas entre modelos**: usar el crosscoder para separar características comunes y específicas entre dos modelos de escala similar, un experimento habitual en interpretabilidad comparativa.
- **Detección de sesgos y conceptos**: analizar qué características latentes responden a conceptos sensibles (género, etnia, toxicidad) para documentar sesgos antes de desplegar el modelo base en producción.
- **Reproducción de experimentos de interpretabilidad**: servir como punto de partida reproducible para investigadores que quieran replicar análisis de SAEs o crosscoders sobre modelos de ~1B parámetros.
- **Evaluación de la calidad de un SAE**: medir métricas como la dispersión, la reconstrucción o la interpretabilidad automática de las características extraídas, comparando con otros SAEs publicados.
- **Docencia y formación**: uso en cursos o talleres de interpretabilidad mecanicista para ilustrar cómo se entrena y analiza un crosscoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo de lenguaje, las métricas relevantes serían propias de SAEs (p. ej. fracción de varianza explicada, número medio de características activas por token, puntuaciones de interpretabilidad automática), pero no constan datos al respecto.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible con precisión. El repositorio ocupa 2,3 GB, por lo que el artefacto en sí cabe holgadamente en GPUs de consumo; sin embargo, aplicar el crosscoder requiere cargar también las activaciones del modelo base de ~1B parámetros, lo que añade varios GB adicionales según la cuantización.
- **GPU recomendadas**: para el crosscoder en solitario, cualquier GPU con ≥4 GB de VRAM (RTX 3060, RTX 4060, etc.). Para el análisis conjunto con el modelo base, se recomienda ≥16 GB (RTX 4080, RTX 4090, A10, L4) o ≥24 GB (RTX 3090, RTX 4090, A5000) si se trabaja con precisión completa.
- **Cabe en GPU de consumo**: sí, el crosscoder por sí solo; el pipeline completo depende del modelo base y de la cuantización elegida.
- **Opciones de despliegue**: no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI. El uso típico es mediante scripts de PyTorch o librerías de interpretabilidad (p. ej. TransformerLens, SAELens, nnsight) cargando los pesos directamente.
- **Latencia y throughput**: no disponible; no aplica en el sentido de inferencia de texto.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otros crosscoders o SAEs publicados (p. ej. los de Anthropic, OpenAI o Google DeepMind), ya que no constan parámetros, métricas ni configuración de entrenamiento de este artefacto. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-maple-1b-skew-2k | no disponible | no aplica | no disponible | other (gated) | Hugging Face, acceso restringido |
| Alternativas de crosscoder/SAE | no disponible | no aplica | no disponible | variable | variable |

## Limitaciones y advertencias

- **Naturaleza del artefacto**: no es un modelo de lenguaje; no debe esperarse generación de texto ni capacidades conversacionales.
- **Acceso restringido**: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso comercial.
- **Licencia "other"**: no se especifican los términos exactos; es imprescindible revisar el archivo de licencia antes de cualquier uso, especialmente comercial.
- **Documentación insuficiente**: no hay model card detallada, ni parámetros, ni métricas de calidad del crosscoder, lo que dificulta evaluar su fidelidad como herramienta de interpretabilidad.
- **Dependencia del modelo base**: la utilidad del crosscoder está ligada al modelo de ~1B parámetros sobre el que se entrenó; no es directamente transferible a otros modelos sin reentrenamiento.
- **Riesgo de interpretaciones erróneas**: las características extraídas por SAEs y crosscoders pueden ser polisémicas o poco fiables; cualquier conclusión sobre el comportamiento del modelo base debe validarse con experimentos adicionales.
- **Sin datos de sesgo**: no se han publicado análisis de sesgos ni de robustez del artefacto.
- **Idiomas**: no disponible; el artefacto no procesa texto de forma directa.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-maple-1b-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
