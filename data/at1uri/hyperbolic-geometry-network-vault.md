# At1uri/hyperbolic-geometry-network-vault

## Resumen

`At1uri/hyperbolic-geometry-network-vault` es un repositorio de investigación publicado en Hugging Face por Ramprasad Atluri (usuario `At1uri`) que recopila implementaciones en Python de geometría hiperbólica aplicada a redes neuronales. No se trata de un modelo de lenguaje entrenado, sino de un "vault" (archivo de referencia) con módulos, documentación teórica y una suite de verificación para operaciones sobre la bola de Poincaré, el hiperboloide de Lorentz y capas basadas en girovecotores de Möbius.

El contenido cubre los fundamentos matemáticos de las redes neuronales hiperbólicas: métrica riemanniana conforme, mapas exponenciales y logarítmicos con punto base general, transporte paralelo, gradiente riemanniano, producto interno de Minkowski, geodésicas de Lorentz e isometrías entre la bola de Poincaré y el hiperboloide. Incluye además una suite de benchmarks que verifica teoremas como la desigualdad triangular y las isometrías.

Su relevancia es acotada: no contiene pesos, tokenizador ni pipeline de inferencia. Es material de referencia para investigadores que trabajan con embeddings jerárquicos, representaciones en espacios de curvatura negativa o arquitecturas geométricas. El repositorio incluye un manifiesto `MANIFEST.json` con hashes SHA-256 para verificar la integridad de los ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código y documentación matemática; no es un modelo neuronal entrenado) |
| Parámetros totales | No disponible (no contiene pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (la documentación está en inglés) |
| Licencia | MIT |
| Formato de pesos | No aplica (código fuente Python; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal entrenada. El repositorio contiene tres módulos de código fuente:

- `src/poincare_ball.py`: mapas exponenciales y logarítmicos con punto base general, transporte paralelo y gradiente riemanniano sobre la bola de Poincaré de curvatura seccional κ = -c < 0, con tensor métrico conforme g_x = (λ_x^c)^2 g_E y factor conforme λ_x^c = 2 / (1 - c‖x‖²).
- `src/lorentz_manifold.py`: producto interno de Minkowski, geodésicas sobre el hiperboloide de Lorentz H_c^n e isometrías con la bola de Poincaré, incluyendo la restricción ⟨y, y⟩_L = -1/c.
- `src/mobius_layers.py`: transformaciones lineales de Möbius y agregación mediante punto medio de Einstein.

No se especifican datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque no existe entrenamiento. La innovación técnica reside en la formulación matemática, no en un pipeline de aprendizaje.

## Capacidades

- Implementación de mapas exponenciales y logarítmicos generales sobre la bola de Poincaré con curvatura configurable.
- Transporte paralelo y cálculo de gradiente riemanniano para optimización en variedades hiperbólicas.
- Conversión isométrica entre la bola de Poincaré y el hiperboloide de Lorentz en espacio de Minkowski R^{1,n}.
- Capas neuronales basadas en transformaciones lineales de Möbius y agregación por punto medio de Einstein.
- Suite de verificación de teoremas geométricos (desigualdad triangular, isometrías) ejecutable con `python benchmarks/eval_hyperbolic_geometry.py`.
- Manifiesto criptográfico SHA-256 (`MANIFEST.json`) para verificar la integridad de los ficheros.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en embeddings jerárquicos: los módulos permiten proyectar estructuras arbóreas (taxonomías, grafos de conocimiento) en la bola de Poincaré, donde el volumen crece exponencialmente y se preservan mejor las relaciones de jerarquía que en espacio euclídeo.
- Reproducción de resultados académicos: la suite de benchmarks verifica numéricamente la desigualdad triangular y las isometrías, útil para validar implementaciones propias de geometría hiperbólica antes de publicar.
- Formación y docencia: el README desarrolla las fórmulas de la métrica conforme, los mapas exp/log y la equivalencia con el hiperboloide, lo que lo convierte en material de referencia para cursos de geometría diferencial aplicada a machine learning.
- Desarrollo de capas personalizadas: `mobius_layers.py` sirve como base para construir capas de atención o agregación en variedades hiperbólicas dentro de frameworks como PyTorch, partiendo de código verificado.
- Validación cruzada de librerías geométricas: los hashes SHA-256 del manifiesto permiten comprobar que una copia local no ha sido alterada, útil en entornos de auditoría o investigación reproducible.
- Punto de partida para modelos de recomendación con estructura jerárquica: la agregación por punto medio de Einstein puede emplearse para combinar embeddings de usuarios e ítems organizados en categorías anidadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El fichero `benchmarks/eval_hyperbolic_geometry.py` es una suite de verificación de teoremas matemáticos, no una evaluación de rendimiento de un modelo.

## Requisitos de hardware

- No requiere GPU: es código Python de álgebra numérica que se ejecuta en CPU.
- Dependencias probables: NumPy para operaciones vectoriales; no se especifican en la información disponible.
- No aplica VRAM ni cuantización, al no existir pesos.
- Despliegue: ejecución directa con `python benchmarks/eval_hyperbolic_geometry.py`; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño de los tensores de entrada y del hardware de CPU.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| At1uri/hyperbolic-geometry-network-vault | Vault de investigación | Código Python + documentación matemática | MIT | Hugging Face |
| geoopt (referencia del ecosistema) | Librería | Optimizadores riemannianos y variedades (Poincaré, Lorentz, esfera) | MIT | PyPI / GitHub |
| hybo (Hyperbolic Bayesian Optimization) | Librería | Optimización bayesiana en espacios hiperbólicos | No disponible | GitHub |

No se dispone de datos de rendimiento comparables, ya que ninguno de estos proyectos es un modelo entrenado con benchmarks públicos de tareas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no puede usarse para inferencia.
- La model card no documenta tests unitarios formales ni cobertura; la verificación se limita al script de benchmarks incluido.
- No se especifican dependencias, versiones de Python ni compatibilidad con frameworks (PyTorch, JAX, TensorFlow), lo que puede complicar la integración.
- Ausencia de datos de validación numérica publicados: no hay tablas de error, comparaciones de precisión en float32/float64 ni resultados de convergencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria ni mantenimiento continuado.
- La licencia MIT permite uso comercial y modificación, pero el autor no ofrece garantías sobre la corrección matemática del código.
- Los resultados de búsqueda web no aportan información adicional relevante sobre el proyecto; el enlace encontrado sobre Coca-Cola es ruido sin relación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/hyperbolic-geometry-network-vault
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web proporcionada.
