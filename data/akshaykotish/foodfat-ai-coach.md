# akshaykotish/foodfat-ai-coach

## Resumen

FoodFat AI coach es un ajuste fino del modelo base `google/gemma-4-E2B-it` (familia Gemma 4, variante E2B de 2.000 millones de parametros efectivos, orientada a ejecucion en dispositivo) desarrollado por el usuario de Hugging Face akshaykotish para la aplicacion FoodFat. El modelo resuelve un problema acotado: ofrecer recomendaciones de nutricion y fitness dentro de una app movil, sin depender de la nube, mediante un artefacto LiteRT-LM cuantizado a int4 que se ejecuta localmente en el dispositivo del usuario.

El ajuste se realizo con QLoRA de rango 16 sobre aproximadamente 800 conversaciones de coaching construidas a partir del catalogo de alimentos y productos de FoodFat, empleando MLX como framework de entrenamiento. Posteriormente los pesos se fusionaron con el modelo base y se convirtieron al formato `.litertlm` con pesos int4 para su integracion en la app.

Su relevancia es practica y de nicho: demuestra un flujo completo de especializacion de un modelo pequeno de Google para un dominio vertical (salud y fitness), con despliegue on-device y licencia Apache 2.0, lo que permite uso comercial. No obstante, el repo tiene un tamano de 5,3 GB, 13 descargas y 0 likes, y la documentacion publicada es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variante E2B); ajuste fino con QLoRA |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; el nombre sugiere ~2.000 millones efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos del artefacto LiteRT-LM); entrenamiento QLoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, int4); pesos fusionados a partir de adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4 en su variante E2B, pensada para inferencia en dispositivo. Sobre esa base se aplico un ajuste fino supervisado con QLoRA de rango 16 usando MLX, sobre un corpus de aproximadamente 800 conversaciones de coaching generadas a partir del catalogo de alimentos y productos de FoodFat. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

Tras el entrenamiento, los adaptadores se fusionaron con los pesos base y el resultado se convirtio a LiteRT-LM con cuantizacion int4, generando un artefacto `.litertlm` listo para ejecutarse en el runtime de Google para dispositivos. No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos) mas alla del propio pipeline de especializacion y conversion.

## Capacidades

- Generacion de texto conversacional orientada a coaching de nutricion y fitness.
- Recomendaciones basadas en el catalogo de alimentos y productos de FoodFat (el corpus de ajuste proviene de ese catalogo).
- Dialogo multi-turno de coaching, segun el formato de las conversaciones de entrenamiento.
- Inferencia on-device mediante el runtime LiteRT-LM, sin llamadas a la nube.
- Capacidades heredadas del modelo base Gemma 4 E2B (razonamiento general, codigo, matematicas, multilingue): no verificadas ni documentadas en este ajuste.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades de vision o audio: no disponible en la documentacion.

## Casos de uso

- Asistente de nutricion dentro de la app FoodFat: el modelo responde en local a preguntas sobre alimentos y productos del catalogo, manteniendo la conversacion sin enviar datos del usuario a servidores externos.
- Recomendacion de alternativas de producto: dado el catalogo de FoodFat, el ajuste permite sugerir sustituciones o comparaciones entre alimentos en funcion de sus valores nutricionales.
- Coaching de habitos fitness: conversaciones guiadas sobre rutinas, objetivos y progreso, con el tono y el formato definidos en las 800 conversaciones de entrenamiento.
- Modo offline en movil: al ejecutarse con LiteRT-LM en el dispositivo, el asistente funciona sin conectividad, util en gimnasios o entornos con red limitada.
- Prototipado de asistentes verticales de salud: el pipeline QLoRA + MLX + LiteRT-LM sirve como plantilla reproducible para especializar modelos Gemma pequenos en otros dominios.
- Privacidad por diseno: aplicaciones que manejan datos de salud pueden procesar las consultas localmente y evitar el envio de informacion sensible a APIs externas.
- Evaluacion de modelos on-device: util para comparar latencia y calidad de un modelo de ~2.000 millones de parametros cuantizado a int4 frente a alternativas en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el artefacto esta pensado para ejecucion on-device con pesos int4, lo que reduce el requisito de memoria frente a los pesos en precision completa.
- GPU recomendadas: no disponible; el runtime objetivo es LiteRT-LM en dispositivos moviles, no GPU de servidor.
- Compatibilidad con GPU de consumo: no documentada; el diseno apunta a hardware movil (CPU/NPU/GPU integrada) mediante LiteRT-LM.
- Opciones de despliegue: runtime LiteRT-LM (formato `.litertlm`) dentro de la app FoodFat; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| FoodFat AI coach (este modelo) | ~2.000 M (base Gemma 4 E2B) | no disponible | Apache 2.0 | `.litertlm` int4, on-device | Ajuste vertical con ~800 conversaciones de dominio |
| google/gemma-4-E2B-it (base) | ~2.000 M | no disponible | Apache 2.0 (segun la model card) | safetensors y variantes del ecosistema Gemma | Modelo generalista sin especializar |
| Alternativas de ~2.000 M para movil | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo da orientacion general de fitness y nutricion, no consejo medico; no debe usarse como sustituto de profesionales sanitarios.
- Riesgo de alucinacion en recomendaciones nutricionales o de salud, especialmente fuera del catalogo de FoodFat con el que se entreno.
- El ajuste se realizo sobre solo ~800 conversaciones, un volumen reducido que limita la cobertura de casos y puede provocar sobreajuste al estilo y contenido del corpus.
- No se documentan idiomas soportados; el comportamiento multilingue del ajuste es incierto.
- No se documenta la longitud de contexto efectiva del artefacto LiteRT-LM.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4 y de los datos del catalogo de FoodFat.
- Documentacion minima: sin pipeline declarado, sin benchmarks y con muy poca adopcion (13 descargas, 0 likes), lo que reduce la validacion externa.
- El formato `.litertlm` esta atado al runtime LiteRT-LM; no es directamente portable a otros motores de inferencia sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshaykotish/foodfat-ai-coach
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LiteRT-LM (runtime de Google para inferencia on-device): no disponible en la informacion proporcionada
- Paper, blog o demo del ajuste: no disponible en la informacion proporcionada
