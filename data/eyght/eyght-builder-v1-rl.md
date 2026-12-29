# Eyght/eyght-builder-v1-rl

## Resumen
Eyght Builder v1-RL es un ajuste fino de la familia Gemma (11,9B parámetros) desarrollado por Eyght y orientado a la generación de código en una sola pasada. El modelo ha sido entrenado con aprendizaje por refuerzo para adoptar un comportamiento de "constructor en un tiro": ante una única instrucción en lenguaje natural produce software completo y autocontenido, sin bucles de investigación, planificación prolongada ni dependencias externas.

Su propuesta diferencial es la disciplina de "cero paradas": en lugar de razonar extensamente antes de escribir, el modelo invierte sus tokens directamente en generar archivos funcionales (webs, juegos, aplicaciones) con todo el CSS y el JavaScript embebido en línea. La distribución se realiza en formato GGUF con cuantización Q5_K_M (~8 GB), pensada para ejecución local con Ollama, llama.cpp o LM Studio, lo que lo hace relevante para flujos de desarrollo con privacidad estricta o sin conexión a la nube.

El modelo está etiquetado únicamente en inglés, hereda la licencia Gemma Terms of Use de Google y se apoya en el modelo base `google/gemma`. Su enfoque en escritura de archivos mediante bloques `FILE` con marcadores EOF permite manejar proyectos multi-archivo desde una sola respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma), ajuste fino por aprendizaje por refuerzo |
| Parametros totales | 11,9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según la configuración de uso recomendada) |
| Tipos de cuantizacion | Q5_K_M (GGUF, ~8,0 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (compatible con Ollama, llama.cpp y LM Studio) |

## Arquitectura y entrenamiento
El modelo parte de la familia Gemma de Google con 11,9B parámetros y se ajusta mediante aprendizaje por refuerzo orientado a un comportamiento agéntico de construcción en un tiro ("one-shot build"). No se proporcionan detalles sobre el corpus de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas complementarias como DPO o SFT previo al RL; en la información disponible no hay datos de composición del dataset ni de la función de recompensa.

La innovación destacada por el autor es la reformulación del comportamiento generativo: en lugar de dedicar tokens a razonamiento extenso o a bucles de investigación, el modelo se entrena para escribir de forma inmediata archivos completos y autocontenidos. La verificación se realiza cargando cada build en un navegador headless real y exigiendo cero errores de JavaScript antes de considerarlo válido, lo que actúa como señal de calidad en el bucle de entrenamiento o evaluación. Los proyectos multi-archivo se estructuran mediante bloques `FILE` con marcadores EOF. El modelo emplea etiquetas think internas para el razonamiento, aunque se recomienda un presupuesto de razonamiento bajo o nulo.

## Capacidades
- Generación de código en una sola pasada a partir de una instrucción breve en lenguaje natural.
- Construcción de sitios web completos con `` y `
