# abbuibuibui/HajimeNagumo-Lora

## Resumen

HajimeNagumo-Lora es un LoRA de personaje para modelos de difusion SDXL de la familia Pony, entrenado por el usuario abbuibuibui sobre la base AutismMix Pony. Representa a Hajime Nagumo, protagonista de la serie *Arifureta: From Commonplace to World's Strongest*, y su proposito es fijar la apariencia del personaje (pelo blanco corto, parche negro en un ojo, ojo rojo y, en algunas generaciones, brazo protesico metalico izquierdo) en tareas de generacion de imagenes.

El repositorio se publica bajo licencia CreativeML OpenRAIL-M y contiene unicamente la linea AutismMix Pony en la carpeta `autism_pony/`. El autor advierte explicitamente de que los pesos no deben cargarse sobre Illustrious ni MOSS, y de que las variantes para esas bases se publicaran mas adelante. El archivo recomendado es `hajime_nagumo-000006.safetensors` (epoca E6), de 456.527.020 bytes, con SHA-256 `1a752c3f1132afda9046fbb669360214be05ddeb18e495bf3eecaecb5e17d940`.

Es relevante para desarrolladores e investigadores que trabajen con personalizacion de personajes en pipelines de difusion: documenta una receta reproducible (65 imagenes fijas, 2 repeticiones, 7 epocas, rango 64 / alpha 32, unas 228 iteraciones de optimizador) y una configuracion de inferencia verificada (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (linea Pony / AutismMix Pony) |
| Parametros totales | no disponible (rango 64 / alpha 32; tamano del archivo E6: 456.527.020 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en, zh (etiquetas del repositorio; los prompts de ejemplo estan en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y alpha 32 aplicado sobre un modelo base SDXL de la familia Pony (AutismMix Pony), no de un modelo completo. El entrenamiento se realizo con 65 imagenes fijas, 2 repeticiones por imagen y 7 epocas, lo que equivale a aproximadamente 228 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural, sin token de activacion especifico para la vestimenta: la ropa debe describirse en el prompt. En prompts con ojos cerrados se omite el color de ojo.

El repositorio expone seis checkpoints numerados (`hajime_nagumo-000001` a `hajime_nagumo-000006`, correspondientes a E1-E6) y un archivo sin numerar `autism_pony/hajime_nagumo.safetensors` que el autor identifica como E7 y que no recomienda. La recomendacion explicita es E6 con peso 1.0. Las imagenes de muestra se generaron sobre AutismMix Confetti con resolucion 832x1216, muestreador Euler a, 24 pasos, CFG 6 y CLIP skip 2. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni metodos de RLHF/DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes de personaje condicionada por prompt de texto, mediante LoRA sobre SDXL Pony.
- Reproduccion consistente de rasgos verificados: pelo blanco corto, parche negro, ojo rojo y brazo protesico metalico izquierdo en algunas generaciones.
- Control de expresion y encuadre mediante prompt (primer plano, perfil, plano medio con abrigo, expresion seria).
- Soporte de prompt negativo con tokens de la familia Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`) y exclusion de rasgos no deseados.
- Descripcion de vestimenta en lenguaje natural sin token de activacion de outfit.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidades multilingues limitadas a los idiomas declarados en el repositorio (en, zh); no hay evaluacion de calidad por idioma.

## Casos de uso

- Generacion de ilustraciones de fan art: aplicar el LoRA con peso 1.0 sobre AutismMix Pony y un prompt con los tokens de calidad Pony para obtener retratos consistentes de Hajime Nagumo en 832x1216.
- Creacion de hojas de personaje para proyectos narrativos: generar vistas de frente, perfil y plano medio con la misma receta (Euler a, 24 pasos, CFG 6, CLIP skip 2) para mantener coherencia visual entre paneles.
- Prototipado de assets para novelas visuales o juegos indie: usar el adaptador para producir expresiones y encuadres base antes de un retoque manual, aprovechando que el personaje queda fijado por el LoRA y no por el prompt.
- Experimentacion en investigacion sobre personalizacion de difusion: el repositorio documenta hiperparametros completos (65 imagenes, 2 repeticiones, 7 epocas, rango 64 / alpha 32, 228 pasos), lo que permite reproducir o comparar recetas de entrenamiento de LoRA de personaje.
- Evaluacion de deriva entre epocas: comparar los checkpoints E1-E6 y el archivo E7 para estudiar sobreajuste y degradacion de la identidad del personaje a lo largo del entrenamiento.
- Integracion en pipelines de generacion por lotes: cargar el safetensors en diffusers o en un frontend compatible con SDXL Pony y automatizar la produccion de variaciones de prompt (expresion, encuadre, vestimenta) con el peso recomendado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tres imagenes de muestra de E6 a peso 1.0 y advierte de que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un LoRA sobre SDXL, los requisitos vienen determinados por el modelo base y la resolucion (832x1216 en los ejemplos).
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la model card.
- Encaje en GPU de consumo: no disponible. No hay datos del autor al respecto.
- Opciones de despliegue: la libreria declarada es `diffusers`; el formato safetensors es compatible con frontends de SDXL que admitan LoRA de la familia Pony. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de otros LoRA de personaje comparables en la informacion disponible, por lo que no es posible establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HajimeNagumo-Lora (este) | LoRA rango 64 / alpha 32 sobre SDXL Pony | no aplica | sin benchmarks publicados | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| Alternativas de LoRA de personaje sobre Pony | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el autor indica explicitamente que los pesos son solo para la linea AutismMix Pony y que no deben cargarse sobre Illustrious ni MOSS. Las variantes para esas bases aun no estan publicadas.
- El archivo sin numerar `autism_pony/hajime_nagumo.safetensors` corresponde a E7 y no es el recomendado; usar E6 a peso 1.0.
- Evaluacion insuficiente: solo hay tres imagenes de muestra seleccionadas, no una matriz completa; el comportamiento fuera de esos encuadres no esta verificado.
- Riesgo de deriva de identidad y de artefactos propios de SDXL/Pony, no cuantificado en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de generar rasgos incorrectos del personaje cuando el prompt no refuerza los tokens verificados.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso derivadas de la licencia OpenRAIL; conviene revisar sus clausulas de uso aceptable antes de un despliegue comercial. Ademas, es una obra derivada no oficial y los derechos del personaje y de la obra original permanecen en sus titulares.
- El modelo base subyacente (AutismMix Pony) tiene su propia licencia y condiciones, que se aplican en cascada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni soporte.
- Idiomas: solo se declaran en y zh; no hay evidencia de calidad con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/HajimeNagumo-Lora
- README en chino (referenciado en la model card): `./README_zh.md` dentro del repositorio
- Carpeta de pesos de la linea Pony: `autism_pony/` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
