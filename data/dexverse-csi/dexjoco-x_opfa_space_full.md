# Dexverse-CSI/DexJoCo-X_OPFA_space_full

## Resumen

DexJoCo-X_OPFA_space_full es un repositorio de artefactos (no un modelo de lenguaje) publicado por Dexverse-CSI que contiene el espacio de acciones compartido de la mano derecha para el baseline OPFA del proyecto DexJoCo-X, orientado a tareas de manipulacion diestra con un solo brazo y siete manos distintas. El paquete incluye un autoencoder OPFA entrenado sobre poses articulares aleatorias, una base PCA de 32 componentes ajustada sobre los fotogramas de entrenamiento de las 21 celdas del benchmark y los ficheros de configuracion necesarios para cargar el espacio.

Su relevancia es practica para investigacion en robotica y aprendizaje por imitacion: define una representacion latente de baja dimension (32 coordenadas principales derivadas de un espacio latente de 1024 dimensiones) que permite comparar y entrenar politicas sobre un espacio de acciones comun entre manos. El repositorio ocupa 0,1 GB y no publica pipeline, licencia ni idiomas.

Hay que subrayar que no se trata de un modelo generativo de texto: no hay arquitectura transformer, ni parametros en el sentido habitual de un LLM, ni ventana de contexto. Las secciones siguientes adaptan la ficha a esa naturaleza y marcan como "no disponible" todo lo que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder OPFA (codificador latente de 1024 dimensiones) con proyeccion PCA a 32 componentes principales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`opfa_autoencoder/last.pt`), base PCA en NumPy (`right_single/pca.npz`), configuracion JSON (`right_single/opfa.json`, `settings.json`) |

## Arquitectura y entrenamiento

El componente principal es un autoencoder OPFA entrenado unicamente con poses articulares aleatorias. Su espacio latente de 1024 dimensiones se reexpresa en sus 32 coordenadas principales mediante una base PCA ajustada sobre los fotogramas de entrenamiento de las 21 celdas del benchmark DexJoCo-X. El resultado es un espacio de acciones compartido para la mano derecha en tareas de un solo brazo, con siete manos representadas.

El repositorio se organiza en dos rutas: `opfa_autoencoder/last.pt` con los pesos del autoencoder y `right_single/` con la base PCA, el fichero de ajustes del cargador (que conserva las rutas del espacio de trabajo original) y `settings.json` con la configuracion del espacio. No se documenta en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo etapas de ajuste fino o refuerzo, dado que el entrenamiento es sobre poses articulares y no sobre texto.

No hay innovaciones de decodificacion especulativa, atencion lineal ni mecanismos equivalentes: el artefacto es una representacion de acciones, no un modelo secuencial.

## Capacidades

- Codificacion y decodificacion de poses articulares de la mano derecha mediante el autoencoder OPFA.
- Proyeccion del espacio latente de 1024 dimensiones a 32 coordenadas principales mediante PCA.
- Espacio de acciones compartido entre siete manos para tareas de un solo brazo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Espacio para mano izquierda: no disponible segun la model card.

## Casos de uso

- Entrenamiento de politicas de manipulacion diestra en simulacion: el espacio de 32 dimensiones reduce la dimensionalidad de la accion frente al latente completo de 1024, lo que simplifica la exploracion y el ajuste de politicas en tareas de un solo brazo.
- Estandarizacion de acciones entre manos: al compartir un unico espacio para siete manos, se pueden entrenar politicas multi-mano o transferir comportamientos entre morfologias sin redefinir el espacio de acciones.
- Evaluacion reproducible del baseline OPFA: el paquete incluye los pesos y la base PCA ajustada sobre las 21 celdas, lo que permite reproducir el baseline en el benchmark DexJoCo-X.
- Generacion de poses sinteticas de mano: el autoencoder, entrenado con poses articulares aleatorias, puede muestrear poses validas en el espacio latente para inicializar demostraciones o aumentar datos.
- Compresion de demostraciones para aprendizaje por imitacion: proyectar trayectorias de mano derecha a 32 coordenadas facilita almacenar y comparar demostraciones en un formato compacto.
- Integracion en pipelines de robotica: los ficheros `opfa.json` y `settings.json` permiten cargar el espacio en el entorno de simulacion original, siempre que se adapten las rutas del espacio de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que cabe con holgura en cualquier GPU consumer, aunque no se detalla el consumo real.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: si, por el tamano del repositorio (0,1 GB), sin datos especificos de latencia.
- Opciones de despliegue: carga directa en PyTorch (`last.pt`) y NumPy (`pca.npz`); no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de espacios de acciones para manos diestras.

## Limitaciones y advertencias

- Solo cubre la mano derecha; la model card indica que el espacio para mano izquierda no esta disponible.
- El autoencoder se entreno unicamente con poses articulares aleatorias, no con trayectorias reales de manipulacion, lo que puede limitar su fidelidad en distribuciones de poses sesgadas hacia tareas concretas.
- La base PCA se ajusto sobre los fotogramas de entrenamiento de las 21 celdas del benchmark; su generalizacion a otros entornos o morfologias no esta documentada.
- El fichero `opfa.json` conserva las rutas del espacio de trabajo original, por lo que la carga requiere ajustar rutas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, benchmarks de texto, cuantizacion).
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual; no obstante, no hay informacion sobre sesgos en la representacion de poses.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_full
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
