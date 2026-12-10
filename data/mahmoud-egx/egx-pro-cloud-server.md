# mahmoud-egx/egx-pro-cloud-server

## Resumen

El repositorio `mahmoud-egx/egx-pro-cloud-server` no contiene un modelo de lenguaje entrenado, sino el codigo fuente de una plataforma de analisis tecnico y cuantitativo para la Bolsa de Egipto (EGX). El autor, `mahmoud-egx`, publica bajo este identificador de Hugging Face un proyecto de ingenieria (version denominada `EGX_PRO_CLOUD_ENGINEERING_RELEASE_2026`, de diciembre de 2026) que combina un motor cuantico local determinista, un sistema de validacion sobre velas OHLCV historicas, un asesor hibrido de cuatro niveles y una aplicacion Android empaquetada con Capacitor.

La pieza central es un motor de analisis que implementa 29 indicadores tecnicos, 10 estrategias cuantitativas, 10 puertas de senal y funcionalidad de backtesting. El proyecto se distribuye como aplicacion Node.js (Express + Vite) con TypeScript, y ofrece un modo de funcionamiento totalmente offline: tanto el motor cuantico como el asesor funcionan sin clave de API ni conexion a internet. La integracion con la API de Gemini es opcional y se activa mediante una variable de entorno en el servidor.

Es relevante advertir que este repositorio no es un modelo de IA en el sentido habitual de Hugging Face (no hay pesos, no hay arquitectura de red neuronal publicada, no hay model card de un LLM). Se trata de un artefacto de software de analisis financiero que utiliza opcionalmente un LLM externo (Gemini) para una capa de redaccion. Por tanto, la mayoria de los parametros tecnicos habituales de una ficha de modelo (parametros, contexto, cuantizacion) no son aplicables y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: aplicacion Node.js/TypeScript (Express + Vite) con motor cuantico determinista; no es un modelo neuronal |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentacion esta en arabe; la interfaz y el dominio son de la Bolsa de Egipto) |
| Licencia | No disponible |
| Formato de pesos | No aplicable: codigo fuente en TypeScript, distribuido como proyecto npm |

## Arquitectura y entrenamiento

El proyecto no entrena ningun modelo. La arquitectura descrita en la model card es la de una aplicacion web full-stack: un servidor Express y un frontend Vite que se ejecutan en el puerto 3000 en modo desarrollo, con compilacion de produccion mediante `npm run build`. El nucleo funcional es un motor cuantico local y determinista que calcula 29 indicadores tecnicos, evalua 10 estrategias cuantitativas y 10 puertas de senal, y ejecuta backtesting sobre datos historicos. La validacion se realiza contra 20 velas OHLCV historicas reales.

La unica capa de IA es un "asesor inteligente hibrido de cuatro niveles" que, segun la documentacion, funciona al 100% sin clave ni internet. La integracion con Gemini API es opcional y se configura mediante la variable `GEMINI_API_KEY` en el servidor, destinada a una "capa de redaccion inteligente". No se detalla que modelo Gemini concreto se invoca, ni la naturaleza del asesor hibrido (si usa heuristicas, reglas o un modelo local). No se especifican datos de entrenamiento, RLHF ni innovaciones de arquitectura neuronal.

## Capacidades

- Calculo de 29 indicadores tecnicos sobre series OHLCV de acciones de la Bolsa de Egipto.
- Evaluacion de 10 estrategias cuantitativas y 10 puertas de senal para la generacion de senales de trading.
- Backtesting historico de estrategias sobre datos de mercado.
- Validacion estricta contra 20 velas OHLCV historicas reales.
- Asesor hibrido de cuatro niveles que opera de forma local y offline.
- Capa opcional de redaccion mediante Gemini API, activable con clave en el servidor.
- Aplicacion Android empaquetada con Capacitor para uso movil.
- Suite de pruebas de ingenieria (secciones 1 a 31) ejecutable con `npx tsx tests/runAllEngineeringTests.ts`.
- Verificacion de tipos y lint mediante `npm run lint`.
- Generacion de diez informes de auditoria (codigo, funcionalidad, integridad de datos, motor cuantico, asesor, rendimiento, Android, seguridad, regresion y final).

## Casos de uso

- Analisis tecnico de acciones del EGX: el motor calcula los 29 indicadores sobre velas OHLCV y permite a un analista revisar tendencias y niveles sin depender de servicios externos.
- Evaluacion de estrategias cuantitativas: las 10 estrategias y 10 puertas de senal permiten filtrar y comparar reglas de entrada y salida antes de operar.
- Backtesting de sistemas de trading: la funcionalidad de backtesting permite estimar el comportamiento historico de una estrategia sobre datos reales de la Bolsa de Egipto.
- Despliegue como aplicacion movil: gracias al empaquetado con Capacitor, el analista puede consultar senales y resultados desde Android en movil.
- Auditoria y control de calidad: los diez informes de ingenieria y la suite de pruebas permiten a un equipo revisar integridad de datos, seguridad y regresiones antes de desplegar.
- Uso en entornos con conectividad limitada o restringida: el motor cuantico y el asesor funcionan sin internet ni clave de API, lo que resulta adecuado para despliegues locales o aislados.
- Generacion de informes redactados: con la clave de Gemini configurada, la capa de redaccion puede producir texto explicativo a partir de los resultados del motor cuantico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de un informe `PERFORMANCE_AUDIT.md` y de una suite de pruebas de regresion, pero no incluye cifras de latencia, throughput ni metricas de calidad del motor cuantico.

## Requisitos de hardware

- No se trata de un modelo de inferencia neuronal: no requiere VRAM ni GPU para el motor cuantico ni para el asesor local.
- Requisitos de software: Node.js 20.x o superior y npm 10.x o superior.
- Puerto de servicio en desarrollo: 3000 (Express + Vite).
- Despliegue: servidor Node.js convencional; la aplicacion Android se empaqueta con Capacitor.
- La capa opcional de Gemini requiere conectividad saliente y una clave de API en el servidor.
- No se especifican requisitos de CPU, RAM ni latencia estimada en la informacion disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje ni un modelo de IA comparable con alternativas de la misma categoria; es una aplicacion de analisis financiero. No se identifican en la informacion proporcionada proyectos comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni una arquitectura neuronal documentada; no debe tratarse como un LLM.
- La licencia no esta declarada, lo que impide conocer las condiciones de uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- No se declaran idiomas soportados ni cobertura geografica mas alla de la Bolsa de Egipto; la documentacion esta en arabe.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El asesor hibrido de cuatro niveles no se describe tecnicamente; se desconoce si incorpora heuristicas, reglas o un modelo local, y su fiabilidad no esta documentada.
- La capa de redaccion depende de Gemini API, un servicio externo sujeto a sus propios terminos, costes y disponibilidad.
- Las senales y el backtesting de un motor cuantico no garantizan resultados futuros; cualquier uso para decisiones de inversion requiere validacion independiente.
- No se han publicado benchmarks de rendimiento ni metricas de calidad en la informacion disponible.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) son posteriores a la fecha de consulta habitual, lo que conviene verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mahmoud-egx/egx-pro-cloud-server
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este proyecto.
