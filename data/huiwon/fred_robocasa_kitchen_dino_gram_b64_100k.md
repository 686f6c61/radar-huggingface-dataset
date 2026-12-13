# huiwon/fred_robocasa_kitchen_dino_gram_b64_100k

## Resumen

FRED (Future-REconstruction Distillation) es un modelo de accion-mundo (world-action model) para robotica desarrollado por el usuario huiwon. Se trata de un checkpoint de investigacion que combina un DiT de video Wan2.2-TI2V-5B con un DiT de acciones, entrenado sobre el dataset de cocina RoboCasa (`robocasa_mg_gr00t_300`). El modelo aprende a predecir estados futuros del entorno y trayectorias de accion de forma conjunta, lo que permite planificar comportamiento motor a partir de observaciones visuales.

El checkpoint corresponde a la receta del README a batch global 64 durante 100.000 pasos, ejecutada sobre 4 GPU H200. Incorpora destilacion auto-supervisada con tecnicas de DINOv2 (centrado Sinkhorn-Knopp del profesor, calentamiento de temperatura de 0.04 a 0.07 en 30.000 pasos, regularizador KoLeo 0.1 y capa de prototipos congelada durante los primeros 1.000 pasos) y anclaje Gram de DINOv3 entre los tokens futuros del estudiante y del profesor, con peso 2.

Es relevante como artefacto de investigacion reproducible en el area de world models para robotica: publica pesos safetensors (32,5 GB), configuracion resuelta, estadisticas del dataset y procesador, aunque el codigo de entrenamiento permanece privado. No es un modelo listo para produccion ni para uso general, sino una referencia para quienes trabajan en difusion de video aplicada a control robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model: DiT de video (Wan2.2-TI2V-5B) + DiT de acciones |
| Parametros totales | no disponible (repo de 32,5 GB; el backbone de video es Wan2.2-TI2V-5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (operasobre clips de video; 16 clips por rango en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo de accion-mundo compuesto por dos difusiones transformer (DiT): un DiT de video derivado de Wan2.2-TI2V-5B que modela la dinamica visual futura, y un DiT de acciones que genera trayectorias motoras condicionadas por esa representacion. El entrenamiento sigue la receta FRED, que combina reconstruccion de futuro con destilacion auto-supervisada.

El entrenamiento se realizo sobre el dataset `robocasa_mg_gr00t_300` (entorno de cocina RoboCasa) con batch global 64 en 4 GPU H200 (16 clips por rango, sin acumulacion de gradientes) durante 100.000 pasos. La destilacion emplea centrado Sinkhorn-Knopp del profesor, calentamiento de temperatura de 0.04 a 0.07 a lo largo de 30.000 pasos, regularizador KoLeo 0.1 sobre el embedding agrupado del estudiante, capa de prototipos congelada los primeros 1.000 pasos y anclaje Gram de DINOv3 entre tokens futuros de estudiante y profesor con peso 2. Se registraron durante la ejecucion la utilizacion de prototipos, la entropia de estudiante y profesor, y la KL.

## Capacidades

- Prediccion de video futuro en entornos de cocina simulados (RoboCasa) a partir de observaciones.
- Generacion de acciones motoras condicionadas por la dinamica visual aprendida.
- Modelado de mundo para planificacion y evaluacion de politicas roboticas.
- Destilacion auto-supervisada con anclaje de representaciones (DINOv2/DINOv3) para mejorar la consistencia de tokens futuros.
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural.
- No dispone de capacidades multilingues ni de interfaz conversacional.
- No se documentan modos especiales (thinking, vision general, audio) fuera del dominio robotico.

## Casos de uso

- Investigacion en world models roboticos: sirve como checkpoint de referencia para reproducir y comparar la receta FRED sobre RoboCasa, ya que incluye configuracion resuelta y estadisticas del dataset.
- Planificacion de politicas en simulacion de cocina: el DiT de video predice estados futuros y el DiT de acciones genera trayectorias, lo que permite evaluar politicas antes de transferirlas a un robot real.
- Estudio de destilacion auto-supervisada: los registros de entropia, KL y utilizacion de prototipos permiten analizar el efecto del anclaje Gram y del centrado Sinkhorn-Knopp.
- Generacion de datos sinteticos de video para aumento de dataset en tareas de manipulacion en cocina.
- Baseline para comparativas de world-action models en entornos domesticos simulados.
- Analisis de estabilidad de entrenamiento a gran escala (100.000 pasos, batch 64, 4 x H200) con tecnicas de regularizacion KoLeo y capa de prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 32,5 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de activaciones.
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; para inferencia se recomienda H100/H200 o A100 de 80 GB por la carga del DiT de video.
- Cabe en GPU de consumo: no disponible; probablemente no en configuraciones de 24 GB sin cuantizacion, no documentado.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fred_robocasa_kitchen_dino_gram_b64_100k | no disponible (backbone Wan2.2-TI2V-5B) | no disponible | no disponible | other | Hugging Face, pesos safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion sin validacion en produccion; no se documentan metricas de exito en tareas.
- Dominio restringido a cocina simulada RoboCasa (`robocasa_mg_gr00t_300`); no generaliza a otros entornos sin reentrenamiento.
- El codigo de entrenamiento es privado (rama `huiwon/robodojo` en `cd938dd`), lo que limita la reproducibilidad completa.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifican restricciones en la model card.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma (no aplica, al no ser un modelo de lenguaje).
- El checkpoint excluye `optimizer.pt`, por lo que no permite reanudar el entrenamiento desde el estado exacto.
- Riesgo de sobreajuste al dataset de cocina y de degradacion fuera de la distribucion de entrenamiento.
- No se documentan requisitos de seguridad ni procedimientos de evaluacion para despliegue fisico en robots.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_dino_gram_b64_100k
- Codigo FRED (privado, referencia): huiwon-jang/FRED, basado en suhyeok-jang/FRED
- No se han encontrado papers, blogs, repos publicos ni demos adicionales en la informacion disponible.
