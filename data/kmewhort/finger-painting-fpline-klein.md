# kmewhort/finger-painting-fpline-klein

## Resumen

Fpline es un adaptador LoRA de rango 32 para el modelo de generacion de imagen FLUX.2 Klein 4B, desarrollado por Kent Mewhort dentro de su proyecto de arte interactivo Finger Painting. Su funcion especifica es permitir que una instalacion de lienzo en vivo incorpore el trazo de un participante (un contorno dibujado) dentro de una pintura ya existente, conservando la composicion previa en lugar de regenerarla desde cero.

El adaptador se entrena sobre FLUX.2 Klein Base 4B y se utiliza en produccion con el pipeline destilado Klein 4B, con dos pasos de generacion y una mapa de plasticidad espacial que protege las regiones ya consolidadas del lienzo. El modelo resuelve un problema muy concreto de los sistemas de generacion interactiva: fusionar una entrada nueva del usuario con un contexto visual persistente sin destruir lo anterior.

Es relevante porque ejemplifica un caso de uso emergente de los LoRA de referencia de imagen: adaptadores pequenos (0,1 GB) acoplados a modelos de difusion de 4B para tareas de edicion condicionada por multiples imagenes de entrada, orientados a instalaciones artisticas interactivas y kioscos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.2 Klein Base 4B, modelo de difusion texto-a-imagen |
| Parametros totales | no disponible (adaptador; rango 32) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`klein4b_fpline_v1.safetensors`) |

## Arquitectura y entrenamiento

Fpline es un LoRA de rango 32 de tipo reference-image, es decir, un adaptador que condiciona el modelo base con imagenes de referencia adicionales. El modelo base es FLUX.2 Klein Base 4B de Black Forest Labs, un modelo de difusion de 4B parametros; el adaptador se entreno sobre la variante Base y se ejecuta en el kiosco con el pipeline destilado Klein 4B.

El entrenamiento utilizo objetivos renderizados con el pipeline de scribble de SD 1.5. Tras filtrar por reconocimiento de objeto, alineacion de lineas y consistencia de fondo, quedaron 779 pares que cubren 228 etiquetas. Se realizaron 4.000 pasos con una tasa de aprendizaje de 0,0001. La receta de entrada exige dos imagenes en orden: primero trazos blancos sobre fondo negro y despues la pintura previa, junto con el trigger `fpline` en el prompt (por ejemplo, `fpline, a sailboat`). El adaptador se carga a escala 1,0 y se recomienda empezar con dos pasos de generacion, usando el mapa de plasticidad espacial del motor para proteger las zonas ya resueltas.

## Capacidades

- Generacion de imagen condicionada por dos referencias visuales (contorno del participante y pintura previa).
- Integracion de un trazo nuevo dentro de una composicion existente sin perder el contenido anterior.
- Control fino mediante el trigger `fpline` y prompts textuales breves que describen el objeto a anadir.
- Compatibilidad con el pipeline destilado Klein 4B, que permite generar en dos pasos.
- Uso previsto en lienzos interactivos en tiempo real y kioscos artisticos.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling ni agentes; es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Instalaciones artisticas interactivas: un visitante dibuja un contorno en una tableta o pantalla y el sistema lo incorpora al lienzo proyectado como un objeto nuevo (por ejemplo, un velero), manteniendo la pintura acumulada de sesiones anteriores.
- Kioscos de museo o ferias: el adaptador permite que cada participante anada un elemento a una obra colectiva sin reiniciar la composicion, gracias al mapa de plasticidad que protege las regiones consolidadas.
- Prototipado de experiencias de co-creacion humano-IA: util para investigar como los usuarios perciben la incorporacion de sus trazos en una imagen generada y medir la aceptacion de la fusion.
- Educacion artistica: un docente puede usar el pipeline para mostrar a alumnos como un boceto simple se convierte en un objeto integrado en una escena pintada, con control sobre el numero de pasos.
- Investigacion en edicion condicionada por multiples imagenes: el LoRA sirve como referencia reproducible para estudiar adaptadores de rango 32 sobre modelos de difusion de 4B con dos entradas visuales.
- Demostraciones de bajo coste computacional: al ejecutarse con dos pasos sobre un modelo destilado de 4B, es adecuado para entornos con GPU de gama media en eventos presenciales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Adiciones reconocidas por el juez (evaluacion a dos pasos) | 25 de 27 |
| Objetos nuevos reconocidos por el juez | 18 de 20 |
| Edge lift (adiciones) | 1,77 |
| Edge lift (objetos nuevos) | 2,07 |

Los datos provienen de la evaluacion del motor a dos pasos descrita en la model card. El autor advierte de que el juez es un modelo y la muestra es pequena, por lo que deben interpretarse con cautela. No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base FLUX.2 Klein 4B y de su cuantizacion.
- GPU recomendadas: no disponibles; el proyecto remite a la configuracion de GPU del README del repositorio.
- Cabe en GPU de consumo: no disponible; el tamano del adaptador (0,1 GB) es minimo, pero el modelo base de 4B condiciona el requisito real.
- Opciones de despliegue: runtime Dreambox del proyecto Finger Painting, con descarga mediante `python -m engine.scripts.download_models --group ink`; tambien descargable con `huggingface_hub`.
- Latencia y throughput: no disponibles; la model card menciona generacion en dos pasos en el pipeline destilado, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fpline (kmewhort/finger-painting-fpline-klein) | LoRA rango 32 sobre FLUX.2 Klein Base 4B | Adaptador; base 4B | no disponible | 25/27 adiciones y 18/20 objetos nuevos (juez, 2 pasos) | no disponible | Publico en Hugging Face |
| FLUX.2 Klein Base 4B | Modelo de difusion texto-a-imagen | 4B | no disponible | no disponible | no disponible | Publico en Hugging Face |
| Alternativas de LoRA de referencia de imagen | Adaptadores sobre modelos de difusion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con adaptadores equivalentes.

## Limitaciones y advertencias

- El autor advierte de errores esperables en etiquetas ambiguas, contornos desconectados y objetos que se solapan estrechamente.
- La evaluacion se basa en un juez automatico y una muestra pequena (27 adiciones y 20 objetos nuevos), por lo que los resultados no son concluyentes.
- La licencia del adaptador no esta especificada; es obligatorio revisar los terminos de los modelos y datasets subyacentes (FLUX.2 Klein Base 4B y el pipeline de scribble de SD 1.5) antes de cualquier uso comercial.
- El adaptador esta disenado para el runtime Dreambox y el pipeline destilado Klein 4B; su comportamiento fuera de ese entorno no esta documentado.
- Requiere una receta de entrada estricta (trazo blanco sobre negro y despues pintura previa) y el trigger `fpline`; no seguirla degrada el resultado.
- No incluye registros de sesiones de visitantes ni imagenes de entrenamiento en el repositorio.
- No hay informacion sobre sesgos, idiomas ni comportamiento multilingue, ya que el adaptador no procesa texto libre mas alla de prompts breves.

## Enlaces

- Hugging Face: https://huggingface.co/kmewhort/finger-painting-fpline-klein
- Repositorio del proyecto Finger Painting: https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- Notas de experimento (evaluacion del LoRA de linea): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp/docs/experiments/2026-12-11-exp8-line-lora.md
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
